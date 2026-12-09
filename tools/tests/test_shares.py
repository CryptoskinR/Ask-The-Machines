#!/usr/bin/env python3
"""Tests for tools/shares.py on small synthetic files. No real data.

Run:  python -m unittest discover -s tools/tests -v        (from the repository root)
Code license: MIT (tools/LICENSE).
"""
import csv
import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, HERE)
import shares as S  # noqa: E402
from test_agreement import make, write  # noqa: E402


def run(tmp):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = S.main(["--outputs", os.path.join(tmp, "outputs"), "--units", os.path.join(tmp, "units.csv"),
                       "--key", os.path.join(tmp, "key.csv"), "--answers", os.path.join(tmp, "answers.csv"),
                       "--out", os.path.join(tmp, "res")])
    return code, buf.getvalue()


def table(tmp, name):
    with open(os.path.join(tmp, "res", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Shares(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        # two model sessions (S-A1 in F with model m1, S-A2 in K1 with model m2), one HSE unit
        claude = [("A1", "Q2", "1", "SAF"), ("A1", "Q2", "2", "SAF"), ("A2", "Q2", "1", "REG"), ("A2", "Q2", "2", "UNC"),
                  ("H1", "Q4", "1", "SAF"), ("A1", "Q6", "1", "4")]
        mistral = [("A1", "Q2", "1", "SAF"), ("A1", "Q2", "2", "REG"), ("A2", "Q2", "1", "REG"), ("A2", "Q2", "2", "REG"),
                   ("H1", "Q4", "1", "SAF"), ("A1", "Q6", "1", "4")]
        make(self.tmp, claude, mistral, hse_ids={"H1"})
        write(os.path.join(self.tmp, "answers.csv"), ["session_id", "condition", "model_dir", "question", "text_clean"],
              [["S-A1", "F", "m1", "Q2", "x"], ["S-A2", "K1", "m2", "Q2", "x"]])

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def rows(self):
        return {(r["group"], r["dimension"], r["value"], r["code"]): r for r in table(self.tmp, "category-shares.csv")}

    def test_runs_and_keeps_model_and_hse_units_apart(self):
        code, out = run(self.tmp)
        self.assertEqual(code, 0, out)
        r = self.rows()
        self.assertEqual(r[("models", "all", "all", "SAF")]["units"], "4")
        self.assertEqual(r[("HSE", "all", "all", "SAF")]["units"], "1")
        self.assertNotIn(("HSE", "condition", "F", "SAF"), r)       # no condition or model for external units

    def test_denominator_is_all_units_and_unc_is_a_row(self):
        run(self.tmp)
        r = self.rows()
        unc = r[("models", "all", "all", "UNC")]
        self.assertEqual((unc["claude_n"], unc["mistral_n"], unc["both_n"], unc["either_n"]), ("1", "0", "0", "1"))
        self.assertEqual(unc["units"], "4")

    def test_interval_by_condition_and_model(self):
        run(self.tmp)
        r = self.rows()
        saf_f = r[("models", "condition", "F", "SAF")]               # F: two units; claude SAF,SAF; mistral SAF,REG
        self.assertEqual((saf_f["claude_n"], saf_f["mistral_n"], saf_f["both_n"], saf_f["either_n"]), ("2", "1", "1", "2"))
        self.assertEqual((saf_f["interval_low"], saf_f["interval_high"]), ("0.500", "1.000"))
        self.assertEqual(r[("models", "model", "m2", "REG")]["both_n"], "1")

    def test_agreed_only_share_is_over_the_agreed_units(self):
        run(self.tmp)
        saf = self.rows()[("models", "all", "all", "SAF")]           # 4 units, 2 agreed (one SAF, one REG)
        self.assertEqual(saf["both_n"], "1")
        self.assertEqual(saf["agreed_only_share"], "0.500")

    def test_answer_presence(self):
        run(self.tmp)
        p = {(r["dimension"], r["value"], r["code"]): r for r in table(self.tmp, "answer-presence.csv")}
        reg = p[("all", "all", "REG")]                               # 2 answers (S-A1 Q2, S-A2 Q2)
        self.assertEqual(reg["answers"], "2")
        self.assertEqual((reg["claude_n"], reg["mistral_n"], reg["both_n"], reg["either_n"]), ("1", "2", "1", "2"))

    def test_session_missing_from_answers_file_fails(self):
        write(os.path.join(self.tmp, "answers.csv"), ["session_id", "condition", "model_dir"], [["S-A1", "F", "m1"]])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("not in the answers file", out)


if __name__ == "__main__":
    unittest.main()

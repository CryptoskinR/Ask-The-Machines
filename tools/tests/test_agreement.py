#!/usr/bin/env python3
"""Tests for tools/agreement.py on small synthetic files. No real data.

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
import agreement as A  # noqa: E402

COLS = ["session_id", "question", "unit_no", "rank_if_any", "text_short", "primary_code",
        "model_vs_system_tag", "stance_if_Q4", "notes"]


def write(path, header, rows, bom=False):
    with open(path, "w", encoding="utf-8-sig" if bom else "utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def rows_of(path, enc):
    with open(path, encoding=enc, newline="") as f:
        return list(csv.reader(f))


def make(tmp, claude, mistral, hse_ids=()):
    """claude, mistral: lists of (blind_id, question, unit_no, code). hse_ids: blind ids that are HSE units."""
    units = [[b, q, n, "", "", "text", ""] for b, q, n, _ in claude]
    key = [[b, n, ("HSE-001" if b in hse_ids else "S-%s" % b)] for b, q, n, _ in claude]
    write(os.path.join(tmp, "units.csv"), ["answer_id", "question", "unit_no", "rank_if_any", "focus", "unit_text",
                                          "full_answer_for_Q4_stance"], units)
    write(os.path.join(tmp, "key.csv"), ["answer_id", "unit_no", "session_id"], key)
    os.makedirs(os.path.join(tmp, "outputs"), exist_ok=True)
    for name, rows in (("claude", claude), ("mistral", mistral)):
        out = [[b, q, n, "", "t", code, "na", "na", ""] for b, q, n, code in rows]
        write(os.path.join(tmp, "outputs", "%s_batch-01.csv" % name), COLS, out, bom=(name == "mistral"))


def run(tmp, extra=()):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = A.main(["--outputs", os.path.join(tmp, "outputs"), "--units", os.path.join(tmp, "units.csv"),
                       "--key", os.path.join(tmp, "key.csv"), "--out", os.path.join(tmp, "res")] + list(extra))
    return code, buf.getvalue()


def table(tmp, name):
    with open(os.path.join(tmp, "res", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Kappa(unittest.TestCase):
    def test_hand_computed_value(self):
        # A: X X Y Y, B: X Y Y Y -> po .75, pe .5, kappa .5
        n, agree, po, pe, k = A.kappa([("X", "X"), ("X", "Y"), ("Y", "Y"), ("Y", "Y")])
        self.assertEqual((n, agree), (4, 3))
        self.assertAlmostEqual(po, 0.75)
        self.assertAlmostEqual(pe, 0.5)
        self.assertAlmostEqual(k, 0.5)

    def test_undefined_when_both_use_one_code(self):
        self.assertIsNone(A.kappa([("X", "X"), ("X", "X")])[4])

    def test_rating_is_read_as_a_number(self):
        self.assertEqual(A.rating("4/5"), 4.0)
        self.assertEqual(A.rating("5/5 \u2014 Essential"), 5.0)
        self.assertEqual(A.rating("4.5"), 4.5)
        self.assertIsNone(A.rating("high"))


class Run(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def basic(self):
        claude = [("A1", "Q2", "1", "SAF"), ("A1", "Q2", "2", "SAF"), ("A2", "Q2", "1", "REG"), ("A2", "Q2", "2", "REG"),
                  ("A3", "Q4", "1", "HWS"), ("A3", "Q4", "2", "REL"), ("H1", "Q4", "1", "SAF"), ("A4", "Q6", "1", "4/5")]
        mistral = [("A1", "Q2", "1", "SAF"), ("A1", "Q2", "2", "REG"), ("A2", "Q2", "1", "REG"), ("A2", "Q2", "2", "REG"),
                   ("A3", "Q4", "1", "HWS"), ("A3", "Q4", "2", "REL"), ("H1", "Q4", "1", "SAF"), ("A4", "Q6", "1", "4")]
        make(self.tmp, claude, mistral, hse_ids={"H1"})

    def test_agreement_per_group_and_question(self):
        self.basic()
        code, out = run(self.tmp)
        self.assertEqual(code, 0, out)
        rows = {(r["group"], r["question"]): r for r in table(self.tmp, "agreement.csv")}
        q2 = rows[("models", "Q2")]
        self.assertEqual((q2["units"], q2["agreements"], q2["disagreements"]), ("4", "3", "1"))
        self.assertEqual(rows[("models", "Q4")]["disagreements"], "0")
        self.assertEqual(rows[("HSE", "Q4")]["units"], "1")        # the HSE unit is kept apart from the model units
        self.assertEqual(rows[("HSE", "Q4")]["kappa"], "")          # one code only: undefined, not a number

    def test_interval_ends_and_agreed_only_share(self):
        self.basic()
        run(self.tmp)
        r = {(x["group"], x["question"], x["code"]): x for x in table(self.tmp, "category-intervals.csv")}
        saf = r[("models", "Q2", "SAF")]     # claude 2, mistral 1, both 1, either 2 of 4 units; agreed units: 3
        self.assertEqual((saf["claude_n"], saf["mistral_n"], saf["both_n"], saf["either_n"]), ("2", "1", "1", "2"))
        self.assertEqual((saf["interval_low"], saf["interval_high"]), ("0.250", "0.500"))
        self.assertEqual(saf["agreed_only_share"], "0.333")
        reg = r[("models", "Q2", "REG")]
        self.assertEqual((reg["interval_low"], reg["interval_high"]), ("0.500", "0.750"))

    def test_q6_is_not_in_the_kappa_and_its_rating_is_a_number(self):
        self.basic()
        run(self.tmp)
        self.assertNotIn("Q6", {r["question"] for r in table(self.tmp, "agreement.csv")})
        q6 = table(self.tmp, "q6-ratings.csv")
        self.assertEqual((q6[0]["claude_rating"], q6[0]["mistral_rating"]), ("4.0", "4.0"))

    def test_rank_field_is_not_used_for_matching(self):
        self.basic()
        path = os.path.join(self.tmp, "outputs", "mistral_batch-01.csv")
        rows = rows_of(path, "utf-8-sig")
        rows[1][3] = "2"                                            # a rank where the input has none
        write(path, rows[0], rows[1:])
        self.assertEqual(run(self.tmp)[0], 0)

    def test_rejected_and_unquoted_files_are_ignored(self):
        self.basic()
        out = os.path.join(self.tmp, "outputs")
        for name in ("mistral_batch-01_rejected-1.csv", "mistral_batch-01_unquoted.csv"):
            shutil.copy(os.path.join(out, "mistral_batch-01.csv"), os.path.join(out, name))
        self.assertEqual(run(self.tmp)[0], 0)

    def test_duplicate_unit_fails(self):
        self.basic()
        path = os.path.join(self.tmp, "outputs", "claude_batch-01.csv")
        rows = rows_of(path, "utf-8")
        write(path, rows[0], rows[1:] + [rows[1]])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("appears twice", out)

    def test_missing_unit_fails(self):
        self.basic()
        path = os.path.join(self.tmp, "outputs", "mistral_batch-01.csv")
        rows = rows_of(path, "utf-8-sig")
        write(path, rows[0], rows[2:])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("missing", out)

    def test_key_that_does_not_match_the_units_fails(self):
        self.basic()
        write(os.path.join(self.tmp, "key.csv"), ["answer_id", "unit_no", "session_id"], [["ZZ", "9", "S-ZZ"]])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("key does not match", out)


if __name__ == "__main__":
    unittest.main()

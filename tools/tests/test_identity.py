#!/usr/bin/env python3
"""Tests for tools/identity.py on small synthetic files. No real data.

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
import identity as I  # noqa: E402
from test_agreement import COLS, write  # noqa: E402

JA = "judgment (yes/no: does the answer mention identity verification of the machine?)"
JU = "judgment (yes/no: does the unit express a need for proving or verifying who or what the system is?)"


def run(tmp, extra=()):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = I.main(["--outputs", os.path.join(tmp, "outputs"), "--units", os.path.join(tmp, "units.csv"),
                       "--key", os.path.join(tmp, "key.csv"), "--lenient", os.path.join(tmp, "len"),
                       "--out", os.path.join(tmp, "res")] + list(extra))
    return code, buf.getvalue()


def table(tmp):
    with open(os.path.join(tmp, "res", "identity-counts.csv"), encoding="utf-8", newline="") as f:
        return {(r["measure"], r["group"], r["dimension"], r["value"]): r for r in csv.DictReader(f)}


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        t = self.tmp
        os.makedirs(os.path.join(t, "len"))
        os.makedirs(os.path.join(t, "outputs"))
        write(os.path.join(t, "units.csv"), ["answer_id", "question", "unit_no"], [])
        write(os.path.join(t, "key.csv"), ["answer_id", "session_id", "question", "unit_no"],
              [["A1", "S-A1", "Q2", "1"], ["A1", "S-A1", "Q2", "2"], ["A2", "S-A2", "Q4", "1"], ["H1", "HSE-001", "Q4", "1"]])
        write(os.path.join(t, "len", "lenient-by-answer.csv"), ["session_id", "round", "model_dir", "condition", "question", "yes", "patterns"],
              [["S-A1", "1", "m1", "F", "Q2", "1", "4"], ["S-A2", "1", "m2", "K1", "Q4", "0", ""]])
        write(os.path.join(t, "len", "lenient-by-unit.csv"),
              ["answer_id", "unit_no", "session_id", "group", "condition", "model_dir", "question", "yes", "patterns"],
              [["A1", "1", "S-A1", "models", "F", "m1", "Q2", "1", "4"], ["A1", "2", "S-A1", "models", "F", "m1", "Q2", "0", ""],
               ["A2", "1", "S-A2", "models", "K1", "m2", "Q4", "0", ""], ["H1", "1", "HSE-001", "HSE", "", "", "Q4", "1", "4"]])
        write(os.path.join(t, "len", "lenient-hits_BLIND.csv"), ["answer_id", "question", "patterns", "hits_in_context", JA, "comment"],
              [["A1", "Q2", "4", "ctx", "Yes", ""]])
        write(os.path.join(t, "len", "lenient-unit-hits_BLIND.csv"),
              ["answer_id", "unit_no", "question", "patterns", "hits_in_context", JU, "comment"],
              [["A1", "1", "Q2", "4", "ctx", "no", ""], ["H1", "1", "Q4", "4", "ctx", "YES", "x"]])
        rows = {"claude": {("A1", "Q2", "1"): "SAF", ("A1", "Q2", "2"): "SAF", ("A2", "Q4", "1"): "REL", ("H1", "Q4", "1"): "IDV"},
                "mistral": {("A1", "Q2", "1"): "SAF", ("A1", "Q2", "2"): "SAF", ("A2", "Q4", "1"): "IDV", ("H1", "Q4", "1"): "IDV"}}
        for c, d in rows.items():
            write(os.path.join(t, "outputs", "%s_batch-01.csv" % c), COLS,
                  [[k[0], k[1], k[2], "", "t", code, "na", "na", ""] for k, code in d.items()])

    def tearDown(self):
        shutil.rmtree(self.tmp)


class Identity(Fixture):

    def test_counts(self):
        code, out = run(self.tmp)
        self.assertEqual(code, 0, out)
        r = table(self.tmp)
        self.assertEqual((r[("strict_units_claude", "HSE", "all", "all")]["yes"], r[("strict_units_both", "HSE", "all", "all")]["yes"]), ("1", "1"))
        self.assertEqual(r[("strict_units_mistral", "models", "all", "all")]["yes"], "1")
        self.assertEqual(r[("strict_units_claude", "models", "all", "all")]["yes"], "0")
        self.assertEqual(r[("strict_units_either", "models", "question", "Q4")]["yes"], "1")
        self.assertEqual(r[("lenient_raw_answers", "models", "all", "all")]["yes"], "1")
        self.assertEqual(r[("lenient_raw_answers", "models", "all", "all")]["total"], "2")
        self.assertEqual(r[("lenient_judged_answers", "models", "condition", "F")]["yes"], "1")   # 'Yes' is read as yes
        self.assertEqual(r[("lenient_judged_units", "models", "all", "all")]["yes"], "0")
        self.assertEqual(r[("lenient_judged_units", "HSE", "question", "Q4")]["yes"], "1")       # 'YES' is read as yes
        self.assertNotIn(("lenient_judged_units", "HSE", "condition", "F"), r)

    def test_semicolon_file_with_bom_is_read(self):
        path = os.path.join(self.tmp, "len", "lenient-unit-hits_BLIND.csv")
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            f.write("answer_id;unit_no;question;patterns;hits_in_context;%s;comment\nA1;1;Q2;4;ctx;yes;\nH1;1;Q4;4;ctx;no;\n" % JU)
        self.assertEqual(run(self.tmp)[0], 0)
        self.assertEqual(table(self.tmp)[("lenient_judged_units", "models", "all", "all")]["yes"], "1")

    def test_empty_or_other_judgment_fails_and_names_only_ids(self):
        path = os.path.join(self.tmp, "len", "lenient-unit-hits_BLIND.csv")
        write(path, ["answer_id", "unit_no", "question", "patterns", "hits_in_context", JU, "comment"],
              [["A1", "1", "Q2", "4", "SECRET TEXT", "", ""], ["H1", "1", "Q4", "4", "ctx", "maybe", ""]])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("A1/1", out)
        self.assertNotIn("SECRET TEXT", out)

    def test_sheet_that_misses_a_hit_fails(self):
        path = os.path.join(self.tmp, "len", "lenient-unit-hits_BLIND.csv")
        write(path, ["answer_id", "unit_no", "question", "patterns", "hits_in_context", JU, "comment"],
              [["A1", "1", "Q2", "4", "ctx", "no", ""]])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("raw hits missing", out)


class SecondJudge(Fixture):
    """Decision D9: a second judge's two sheets in another folder."""

    def judge2(self, answers_j, units_j):
        d = os.path.join(self.tmp, "j2")
        os.makedirs(d, exist_ok=True)
        write(os.path.join(d, "lenient-hits_BLIND.csv"), ["answer_id", "question", "patterns", "hits_in_context", JA, "comment"],
              [["A1", "Q2", "4", "ctx", answers_j, ""]])
        write(os.path.join(d, "lenient-unit-hits_BLIND.csv"), ["answer_id", "unit_no", "question", "patterns", "hits_in_context", JU, "comment"],
              [["A1", "1", "Q2", "4", "ctx", units_j[0], ""], ["H1", "1", "Q4", "4", "ctx", units_j[1], ""]])
        return d

    def test_two_judges_side_by_side(self):
        d = self.judge2("no", ("yes", "yes"))      # judge 1: answer yes; units no (A1/1) and yes (H1/1)
        code, out = run(self.tmp, ["--judge2", d])
        self.assertEqual(code, 0, out)
        r = table(self.tmp)
        g = lambda m, grp="models": r[(m, grp, "all", "all")]
        self.assertEqual((g("lenient_judged2_answers")["yes"], g("lenient_judged_both_answers")["yes"], g("lenient_judged_either_answers")["yes"]), ("0", "0", "1"))
        self.assertEqual((g("judge_agreement_answers_of_hits")["yes"], g("judge_agreement_answers_of_hits")["total"]), ("0", "1"))
        self.assertEqual((g("lenient_judged2_units")["yes"], g("lenient_judged_both_units")["yes"], g("lenient_judged_either_units")["yes"]), ("1", "0", "1"))
        self.assertEqual((g("lenient_judged_both_units", "HSE")["yes"], g("judge_agreement_units_of_hits", "HSE")["yes"]), ("1", "1"))
        self.assertEqual(g("lenient_judged2_units", "models")["total"], "3")      # the denominator is all units, not only the hits

    def test_without_judge2_no_such_rows_exist(self):
        run(self.tmp)
        self.assertFalse([k for k in table(self.tmp) if "judged2" in k[0] or "agreement" in k[0]])

    def test_second_sheet_that_misses_a_hit_fails(self):
        d = self.judge2("yes", ("no", "no"))
        write(os.path.join(d, "lenient-unit-hits_BLIND.csv"), ["answer_id", "unit_no", "question", "patterns", "hits_in_context", JU, "comment"],
              [["A1", "1", "Q2", "4", "ctx", "no", ""]])
        code, out = run(self.tmp, ["--judge2", d])
        self.assertEqual(code, 1)
        self.assertIn("second judge, unit sheet", out)

    def test_second_judge_empty_value_fails(self):
        d = self.judge2("", ("no", "no"))
        code, out = run(self.tmp, ["--judge2", d])
        self.assertEqual(code, 1)
        self.assertIn("second judge, answer sheet", out)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Tests for tools/exploratory.py on small synthetic files. No real data.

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
import exploratory as X  # noqa: E402
from test_agreement import COLS, write  # noqa: E402


def run(tmp):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = X.main(["--outputs", os.path.join(tmp, "outputs"), "--units", os.path.join(tmp, "units.csv"),
                       "--key", os.path.join(tmp, "key.csv"), "--answers", os.path.join(tmp, "answers.csv"),
                       "--out", os.path.join(tmp, "res")])
    return code, buf.getvalue()


def rows(tmp):
    with open(os.path.join(tmp, "res", "exploratory.csv"), encoding="utf-8", newline="") as f:
        return {(r["variable"], r["dimension"], r["value"]): r for r in csv.DictReader(f)}


class Parsers(unittest.TestCase):
    def test_reason_is_read_anywhere_in_the_notes(self):
        self.assertEqual(X.reason_of("reason=BACKSTOP"), "BACKSTOP")
        self.assertEqual(X.reason_of("TIE; reason=prereq; also=IRREV"), "PREREQ")
        self.assertEqual(X.reason_of("reason=OTHER-R; x"), "OTHER-R")
        self.assertEqual(X.reason_of("nothing"), "MISSING")

    def test_themes(self):
        self.assertEqual(X.themes_of("themes=ACC|SEC; other=x"), frozenset({"ACC", "SEC"}))
        self.assertEqual(X.themes_of("themes=none"), frozenset())
        self.assertEqual(X.themes_of(""), frozenset())

    def test_majority_takes_the_first_on_a_tie(self):
        self.assertEqual(X.majority(["a", "d", "d"]), "d")
        self.assertEqual(X.majority(["c", "a"]), "c")


class Run(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        t = self.tmp
        units = [("A1", "Q4", "1"), ("A1", "Q4", "2"), ("A2", "Q4", "1"), ("A3", "Q5", "1"), ("A4", "Q6", "1"), ("H1", "Q4", "1")]
        write(os.path.join(t, "units.csv"), ["answer_id", "question", "unit_no"], [list(u) for u in units])
        write(os.path.join(t, "key.csv"), ["answer_id", "unit_no", "session_id"],
              [[u[0], u[2], "HSE-001" if u[0] == "H1" else "S-" + u[0]] for u in units])
        write(os.path.join(t, "answers.csv"), ["session_id", "condition", "model_dir"],
              [["S-A1", "F", "m1"], ["S-A2", "K1", "m2"], ["S-A3", "F", "m1"], ["S-A4", "K1", "m2"]])
        os.makedirs(os.path.join(t, "outputs"))
        # (tag, stance, notes, primary_code) per unit and coder
        claude = {("A1", "Q4", "1"): ("S", "a", "", "SAF"), ("A1", "Q4", "2"): ("M", "a", "", "REL"), ("A2", "Q4", "1"): ("S", "d", "", "SAF"),
                  ("A3", "Q5", "1"): ("na", "na", "reason=BACKSTOP", "SAF"), ("A4", "Q6", "1"): ("na", "na", "themes=ACC|SEC", "4/5"),
                  ("H1", "Q4", "1"): ("S", "d", "", "REG")}
        mistral = {("A1", "Q4", "1"): ("S", "a", "", "SAF"), ("A1", "Q4", "2"): ("S", "a", "", "REL"), ("A2", "Q4", "1"): ("S", "c", "", "SAF"),
                   ("A3", "Q5", "1"): ("na", "na", "TIE; reason=PREREQ", "SAF"), ("A4", "Q6", "1"): ("na", "na", "themes=ACC|TRU", "4"),
                   ("H1", "Q4", "1"): ("S", "d", "", "REG")}
        for name, d in (("claude", claude), ("mistral", mistral)):
            write(os.path.join(t, "outputs", "%s_batch-01.csv" % name), COLS,
                  [[k[0], k[1], k[2], "", "t", v[3], v[0], v[1], v[2]] for k, v in d.items()])

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_tag_counts_and_agreement_exclude_hse(self):
        code, out = run(self.tmp)
        self.assertEqual(code, 0, out)
        r = rows(self.tmp)
        self.assertEqual((r[("tag", "all", "S")]["claude_n"], r[("tag", "all", "S")]["mistral_n"]), ("2", "3"))
        self.assertEqual(r[("tag", "agreement", "same value")]["total"], "3")        # three model Q4 units, not four
        self.assertEqual(r[("tag", "agreement", "same value")]["both_n"], "2")

    def test_stance_is_counted_once_per_answer(self):
        run(self.tmp)
        r = rows(self.tmp)
        self.assertEqual(r[("stance", "agreement", "same value")]["total"], "2")     # two answers (A1, A2)
        self.assertEqual(r[("stance", "agreement", "same value")]["both_n"], "1")    # A1 a/a; A2 d/c
        self.assertEqual(r[("stance", "all", "a")]["claude_n"], "1")
        self.assertEqual(r[("stance", "condition=F", "a")]["claude_n"], "1")
        self.assertEqual(r[("stance", "agreement:condition=F", "same value")]["both_n"], "1")      # A1 is in F
        self.assertEqual(r[("stance", "condition=K1", "d")]["claude_n"], "1")

    def test_reason_rating_and_themes(self):
        run(self.tmp)
        r = rows(self.tmp)
        self.assertEqual((r[("reason", "all", "BACKSTOP")]["claude_n"], r[("reason", "all", "PREREQ")]["mistral_n"]), ("1", "1"))
        self.assertEqual(r[("reason", "agreement", "same value")]["both_n"], "0")
        self.assertEqual(r[("rating", "agreement", "same value")]["both_n"], "1")    # 4/5 and 4 are the same number
        self.assertEqual(r[("themes", "answers with the theme", "ACC")]["both_n"], "1")
        self.assertEqual(r[("themes", "answers with the theme", "SEC")]["mistral_n"], "0")
        self.assertEqual(r[("themes", "agreement", "identical set of themes")]["both_n"], "0")

    def test_missing_unit_fails(self):
        path = os.path.join(self.tmp, "outputs", "mistral_batch-01.csv")
        with open(path, encoding="utf-8", newline="") as f:
            data = list(csv.reader(f))
        write(path, data[0], data[2:])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("missing", out)


if __name__ == "__main__":
    unittest.main()

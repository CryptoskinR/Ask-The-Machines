#!/usr/bin/env python3
"""Tests for tools/sensitivity.py on small synthetic files. No real data.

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
import sensitivity as V  # noqa: E402
from test_agreement import COLS, make, write  # noqa: E402


def run(tmp):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = V.main(["--outputs", os.path.join(tmp, "outputs"), "--units", os.path.join(tmp, "units.csv"),
                       "--key", os.path.join(tmp, "key.csv"), "--out", os.path.join(tmp, "res")])
    return code, buf.getvalue()


def table(tmp, name):
    with open(os.path.join(tmp, "res", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def set_notes(tmp, coder, notes_by_unit):
    path = os.path.join(tmp, "outputs", "%s_batch-01.csv" % coder)
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    for r in rows[1:]:
        key = (r[0], r[1], r[2])
        if key in notes_by_unit:
            r[8] = notes_by_unit[key]
    write(path, rows[0], rows[1:])


class Flags(unittest.TestCase):
    def test_flag_is_the_first_item_of_the_notes(self):
        self.assertEqual(V.flag_of("I1"), "I1")
        self.assertEqual(V.flag_of("I1; reason"), "I1")
        self.assertEqual(V.flag_of("cyber"), "cyber")
        self.assertEqual(V.flag_of("TIE; I1"), "")             # not the first item
        self.assertEqual(V.flag_of("cybersecurity talk"), "")  # a word that only starts like the flag
        self.assertEqual(V.flag_of(""), "")

    def test_relabel_touches_only_the_matching_code(self):
        self.assertEqual(V.relabel("HWS", "I1", "I1-recoded"), "REL")
        self.assertEqual(V.relabel("REL", "I1", "I1-recoded"), "REL")
        self.assertEqual(V.relabel("HWS", "", "I1-recoded"), "HWS")
        self.assertEqual(V.relabel("HWS", "I1", "as-coded"), "HWS")
        self.assertEqual(V.relabel("SAF", "cyber", "cyber-separate"), "SAF-cyber")
        self.assertEqual(V.relabel("REG", "cyber", "cyber-separate"), "REG")


class Run(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        claude = [("A1", "Q2", "1", "HWS"), ("A1", "Q2", "2", "HWS"), ("A2", "Q2", "1", "SAF"), ("A2", "Q2", "2", "SAF"),
                  ("H1", "Q4", "1", "SAF")]
        mistral = [("A1", "Q2", "1", "HWS"), ("A1", "Q2", "2", "HWS"), ("A2", "Q2", "1", "SAF"), ("A2", "Q2", "2", "SAF"),
                   ("H1", "Q4", "1", "SAF")]
        make(self.tmp, claude, mistral, hse_ids={"H1"})
        set_notes(self.tmp, "claude", {("A1", "Q2", "1"): "I1", ("A2", "Q2", "1"): "cyber", ("H1", "Q4", "1"): "cyber"})
        set_notes(self.tmp, "mistral", {("A1", "Q2", "1"): "I1; x", ("A1", "Q2", "2"): "I1", ("A2", "Q2", "2"): "cyber"})

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def rows(self):
        return {(r["group"], r["variant"], r["code"]): r for r in table(self.tmp, "sensitivity.csv")}

    def test_i1_recoding_moves_units_from_hws_to_rel(self):
        self.assertEqual(run(self.tmp)[0], 0)
        r = self.rows()
        base = r[("models", "as-coded", "HWS")]
        self.assertEqual((base["claude_n"], base["mistral_n"], base["both_n"]), ("2", "2", "2"))
        hws = r[("models", "I1-recoded", "HWS")]       # claude recodes 1 unit, mistral 2: one HWS left each
        self.assertEqual((hws["claude_n"], hws["mistral_n"], hws["both_n"], hws["either_n"]), ("1", "0", "0", "1"))
        rel = r[("models", "I1-recoded", "REL")]       # unit 1 is REL for both; unit 2 is REL only for mistral
        self.assertEqual((rel["claude_n"], rel["mistral_n"], rel["both_n"], rel["either_n"]), ("1", "2", "1", "2"))

    def test_cyber_is_shown_separately(self):
        run(self.tmp)
        r = self.rows()
        core = r[("models", "cyber-separate", "SAF")]
        cyb = r[("models", "cyber-separate", "SAF-cyber")]
        self.assertEqual((core["claude_n"], core["mistral_n"]), ("1", "1"))
        self.assertEqual((cyb["claude_n"], cyb["mistral_n"], cyb["both_n"], cyb["either_n"]), ("1", "1", "0", "2"))

    def test_hse_is_kept_apart(self):
        run(self.tmp)
        r = self.rows()
        self.assertEqual(r[("HSE", "cyber-separate", "SAF-cyber")]["units"], "1")
        self.assertEqual(r[("HSE", "cyber-separate", "SAF-cyber")]["claude_n"], "1")
        self.assertNotIn(("HSE", "I1-recoded", "REL"), r)       # no HWS flagged in the HSE group

    def test_flag_counts(self):
        run(self.tmp)
        f = {(r["group"], r["flag"]): r for r in table(self.tmp, "flag-counts.csv")}
        i1 = f[("models", "I1")]
        self.assertEqual((i1["claude_n"], i1["mistral_n"], i1["both_n"], i1["either_n"]), ("1", "2", "1", "2"))

    def test_incomplete_coder_file_fails(self):
        path = os.path.join(self.tmp, "outputs", "mistral_batch-01.csv")
        with open(path, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        write(path, rows[0], rows[2:])
        code, out = run(self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("missing", out)


if __name__ == "__main__":
    unittest.main()

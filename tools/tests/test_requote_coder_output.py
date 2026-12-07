#!/usr/bin/env python3
"""Tests for tools/requote_coder_output.py (synthetic data). Code license: MIT (tools/LICENSE)."""
import csv
import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools"))
import check_coder_output as C  # noqa: E402
import requote_coder_output as R  # noqa: E402

HEAD = ",".join(C.COLS) + "\n"


class TestRequote(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def run_tool(self, body):
        src, dst = os.path.join(self.tmp, "raw.csv"), os.path.join(self.tmp, "fixed.csv")
        with open(src, "w", encoding="utf-8", newline="") as f:
            f.write(HEAD + body)
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = R.main(src, dst)
        rows = None
        if os.path.exists(dst):
            with open(dst, encoding="utf-8", newline="") as f:
                rows = list(csv.reader(f))
        return code, buf.getvalue(), rows, src, dst

    def test_commas_in_text_short_are_quoted_and_nothing_else_changes(self):
        body = ("M1,Q2,1,1,short text, with a comma, and another,SAF,na,na,\n"
                "M2,Q4,1,,plain,OVS,M,b,\n"
                "M3,Q6,1,,rated, with comma,5/5 (essential),na,na,themes=ACC|SEC\n")
        code, out, rows, src, dst = self.run_tool(body)
        self.assertEqual(code, 0, out)
        self.assertEqual(rows[1][4], "short text, with a comma, and another")
        self.assertEqual(rows[1][5:], ["SAF", "na", "na", ""])
        self.assertEqual(rows[2], ["M2", "Q4", "1", "", "plain", "OVS", "M", "b", ""])
        self.assertEqual(rows[3][4], "rated, with comma")
        self.assertEqual(rows[3][5], "5/5 (essential)")
        # same text before and after
        with open(src, encoding="utf-8") as f:
            raw = f.read()
        flat = lambda txt: [x for r in csv.reader(io.StringIO(txt)) for x in r]          # noqa: E731
        with open(dst, encoding="utf-8") as f:
            self.assertEqual(",".join(flat(raw)), ",".join(flat(f.read())))
        self.assertIn("2 rows requoted", out)

    def test_commas_in_notes_are_found_too(self):
        code, out, rows, *_ = self.run_tool("M1,Q5,1,,text,SAF,na,na,reason=BACKSTOP, because x, and y\n")
        self.assertEqual(code, 0, out)
        self.assertEqual(rows[1][8], "reason=BACKSTOP, because x, and y")

    def test_ambiguous_or_short_rows_stop_the_tool_and_write_nothing(self):
        # a row with too few fields cannot be read, and the tool then writes nothing
        code, out, rows, *_ = self.run_tool("M1,Q2,1,1,a,b,SAF,na,na,\nM2,Q2,1,1,short\n")
        self.assertEqual(code, 1)
        self.assertIsNone(rows)
        self.assertIn("fewer than 9", out)
        self.assertNotIn("short", out)                          # the text of a row is never printed

    def test_wrong_header_is_refused(self):
        src, dst = os.path.join(self.tmp, "r.csv"), os.path.join(self.tmp, "o.csv")
        with open(src, "w", encoding="utf-8") as f:
            f.write("M1,Q5,1,,t,SAF,na,na,reason=x\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = R.main(src, dst)
        self.assertEqual(code, 1)
        self.assertIn("header row is not the required one", buf.getvalue())

    def test_repaired_file_passes_the_checker(self):
        units = os.path.join(self.tmp, "units.csv")
        with open(units, "w", encoding="utf-8", newline="") as f:
            f.write("answer_id,question,unit_no,rank_if_any,focus,unit_text,full_answer_for_Q4_stance\nM1,Q5,1,,,x,\n")
        code, out, rows, src, dst = self.run_tool("M1,Q5,1,,keep it, always,SAF,na,na,reason=BACKSTOP\n")
        self.assertEqual(code, 0, out)
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(C.main(dst, units), 0, buf.getvalue())

    def test_does_not_overwrite(self):
        code, out, rows, src, dst = self.run_tool("M1,Q5,1,,t,SAF,na,na,reason=x\n")
        self.assertEqual(R.main(src, dst), 1)


if __name__ == "__main__":
    unittest.main()

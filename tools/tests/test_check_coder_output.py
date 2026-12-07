#!/usr/bin/env python3
"""Tests for the header handling of tools/check_coder_output.py (synthetic data).
Code license: MIT (tools/LICENSE)."""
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

BLIND = "answer_id,question,unit_no,rank_if_any,focus,unit_text,full_answer_for_Q4_stance\nM100,Q5,1,,,keep this,\n"
GOOD = ",".join(C.COLS) + "\nM100,Q5,1,,keep this,SAF,na,na,reason=BACKSTOP\n"


class TestHeader(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.blind = self.write("blind.csv", BLIND)

    def write(self, name, text):
        p = os.path.join(self.tmp, name)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        return p

    def run_check(self, text):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = C.main(self.write("out.csv", text), self.blind)
        return code, buf.getvalue()

    def test_code_fence_is_reported_not_a_crash(self):
        code, out = self.run_check("```csv\n" + GOOD + "```\n")
        self.assertEqual(code, 1)
        self.assertIn("code fence", out)

    def test_semicolons_are_reported_not_a_crash(self):
        code, out = self.run_check(GOOD.replace(",", ";"))
        self.assertEqual(code, 1)
        self.assertIn("not comma-separated", out)

    def test_missing_header_row_is_reported_with_the_field_count(self):
        code, out = self.run_check("M100,Q6,1,,text,5/5 (essential),na,themes=ACC\nM200,Q6,1,,text,4/5,na,themes=SEC\n")
        self.assertEqual(code, 1)
        self.assertIn("header row is missing", out)
        self.assertIn("the row has 8 fields instead of 9", out)
        self.assertNotIn("themes", out)                              # a coded row is never echoed
        full = GOOD.split("\n", 1)[1]                                # the same file without its header, all nine fields
        code, out = self.run_check(full + full)
        self.assertEqual(code, 1)
        self.assertIn("only the header row is missing", out)
        self.assertNotIn("BACKSTOP", out)

    def test_wrong_column_name_is_reported(self):
        code, out = self.run_check(GOOD.replace("session_id", "answer_id", 1))
        self.assertEqual(code, 1)
        self.assertIn("header differs", out)


if __name__ == "__main__":
    unittest.main()

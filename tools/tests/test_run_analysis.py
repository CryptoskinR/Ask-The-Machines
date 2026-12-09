#!/usr/bin/env python3
"""Tests for tools/run_analysis.py with the five tools replaced by stand-ins. No real data.

Run:  python -m unittest discover -s tools/tests -v        (from the repository root)
Code license: MIT (tools/LICENSE).
"""
import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import run_analysis as R  # noqa: E402


def fake(name, fail=False, calls=None, out_files=()):
    def main(args):
        calls.append((name, args))
        out = args[args.index("--out") + 1]
        os.makedirs(out, exist_ok=True)
        for f in out_files:
            with open(os.path.join(out, f), "w") as fh:
                fh.write("x\n")
        print("output of " + name)
        return 1 if fail else 0
    return main


class Runner(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_with(self, fail=None, extra=()):
        calls = []
        patches = [mock.patch.object(getattr(R, n), "main", fake(n, n == fail, calls, R.PUBLIC_TABLES if n == "agreement" else ()))
                   for n in ("agreement", "shares", "sensitivity", "identity", "exploratory")]
        for p in patches:
            p.start()
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                code = R.main(["--units", "u.csv", "--key", "k.csv", "--out", os.path.join(self.tmp, "out")] + list(extra))
        finally:
            for p in patches:
                p.stop()
        return code, buf.getvalue(), calls

    def test_runs_the_five_tools_in_order_and_writes_the_summary(self):
        code, out, calls = self.run_with()
        self.assertEqual(code, 0)
        self.assertEqual([c[0] for c in calls], ["agreement", "shares", "sensitivity", "identity", "exploratory"])
        with open(os.path.join(self.tmp, "out", "summary.txt"), encoding="utf-8") as f:
            self.assertIn("=== identity ===\noutput of identity", f.read())

    def test_judge2_goes_to_identity_only(self):
        code, out, calls = self.run_with(extra=["--judge2", "j2"])
        self.assertEqual(code, 0)
        with_j2 = [c[0] for c in calls if "--judge2" in c[1]]
        self.assertEqual(with_j2, ["identity"])

    def test_stops_at_the_first_failure_and_writes_no_summary(self):
        code, out, calls = self.run_with(fail="sensitivity")
        self.assertEqual(code, 1)
        self.assertEqual([c[0] for c in calls], ["agreement", "shares", "sensitivity"])
        self.assertIn("STOPPED: sensitivity failed", out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "out", "summary.txt")))

    def test_nothing_is_published_without_the_flag(self):
        pub = os.path.join(self.tmp, "pub")
        self.run_with()
        self.assertFalse(os.path.exists(pub))

    def test_publish_copies_only_the_aggregated_tables(self):
        pub = os.path.join(self.tmp, "pub")
        code, out, _ = self.run_with(extra=["--publish", pub])
        self.assertEqual(code, 0)
        self.assertEqual(sorted(os.listdir(pub)), sorted(R.PUBLIC_TABLES))
        for private in ("merged-codes.csv", "q6-ratings.csv", "summary.txt"):
            self.assertNotIn(private, os.listdir(pub))


if __name__ == "__main__":
    unittest.main()

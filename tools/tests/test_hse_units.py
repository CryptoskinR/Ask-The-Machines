#!/usr/bin/env python3
"""Integrity test of analysis/external-sources/hse-rr1214-units.csv (the real file, not a fixture).

Run:  python -m unittest discover -s tools/tests -v        (from the repository root)
Code license: MIT (tools/LICENSE).
"""
import csv
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "analysis", "external-sources", "hse-rr1214-units.csv")


def ws(s):
    return re.sub(r"\s+", " ", s).strip()


class TestHseUnits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(PATH, encoding="utf-8", newline="") as f:
            cls.rows = list(csv.DictReader(f))

    def test_ids_are_unique_and_complete(self):
        ids = [r["unit_id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sorted(ids), ["HSE-%03d" % i for i in range(1, len(ids) + 1)])

    def test_kinds_and_lengths(self):
        for r in self.rows:
            self.assertIn(r["kind"], ("quote", "paraphrase"), r["unit_id"])
            self.assertTrue(ws(r["text"]), r["unit_id"])
            if r["kind"] == "quote":
                self.assertLessEqual(len(r["text"].split()), 25, r["unit_id"])

    def test_focus_is_a_verbatim_part_of_the_text(self):
        for r in self.rows:
            if ws(r["focus"]):
                self.assertIn(ws(r["focus"]), ws(r["text"]), r["unit_id"])

    def test_units_that_share_a_text_each_have_their_own_focus(self):
        by = {}
        for r in self.rows:
            by.setdefault((r["section"], ws(r["text"])), []).append(ws(r["focus"]))
        for (sec, text), foci in by.items():
            if len(foci) > 1:
                self.assertTrue(all(foci) and len(set(foci)) == len(foci), "%s: %s" % (sec, foci))


if __name__ == "__main__":
    unittest.main()

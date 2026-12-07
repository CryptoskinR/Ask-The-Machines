#!/usr/bin/env python3
"""Tests for tools/oth_checkpoint.py on synthetic units (the fixture of test_batches.py). No real data.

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
import make_coder_batches as B  # noqa: E402
import oth_checkpoint as O  # noqa: E402
from test_batches import make_fixture  # noqa: E402

COLS = ["session_id", "question", "unit_no", "rank_if_any", "text_short", "primary_code", "model_vs_system_tag", "stance_if_Q4", "notes"]


def run(mod, argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = mod.main(argv)
    return code, buf.getvalue()


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class TestCheckpoint(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.units, self.key = make_fixture(self.tmp)
        self.out = os.path.join(self.tmp, "coding")
        run(B, ["batches", "--units", self.units, "--out", self.out])
        self.u = rows_of(self.units)
        k = rows_of(self.key)
        self.info = {r["answer_id"]: (r["session_id"], r["question"]) for r in k}
        self.scope = O.model_answers_in_order(self.u, k)[:30]

    def coded(self, name, oth_in_scope=0, oth_elsewhere=True, unc_in_scope=0, drop=0):
        """A coder file for all units: HWS everywhere; `oth_in_scope` units of the scope coded OTH,
        `unc_in_scope` coded UNC; external units and Q6 rows coded OTH (they must not count)."""
        rows, n_oth, n_unc = [], 0, 0
        for r in self.u:
            sid, q = self.info[r["answer_id"]]
            code = "HWS"
            if r["answer_id"] in self.scope:
                if n_oth < oth_in_scope:
                    code, n_oth = "OTH", n_oth + 1
                elif n_unc < unc_in_scope:
                    code, n_unc = "UNC", n_unc + 1
            elif oth_elsewhere and (sid.startswith("HSE-") or q == "Q6"):
                code = "OTH"
            rows.append([r["answer_id"], q if not sid.startswith("HSE-") else "Q4", r["unit_no"], "", "t", code, "na", "na", ""])
        if drop:
            rows = rows[:-drop]
        path = os.path.join(self.tmp, name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(COLS)
            w.writerows(rows)
        return path

    def n_units(self):
        return sum(1 for r in self.u if r["answer_id"] in set(self.scope))

    def test_prefix_names_the_batches_that_hold_the_first_30_model_answers(self):
        code, out = run(O, ["prefix", "--units", self.units, "--key", self.key, "--batches", self.out])
        self.assertEqual(code, 0, out)
        import re
        b = int(re.search(r"end in batch (\d+)", out).group(1))
        self.assertIn(b, (2, 3, 4))
        # the 30th model answer is really in that batch and not in an earlier one
        ids_by_batch = {int(m["batch"]): {r["answer_id"] for r in rows_of(os.path.join(self.out, m["file"]))}
                        for m in rows_of(os.path.join(self.out, "batches.csv"))}
        self.assertIn(self.scope[-1], ids_by_batch[b])
        self.assertTrue(all(self.scope[-1] not in ids_by_batch[i] for i in range(1, b)))
        # nothing in the output names an answer or a group
        self.assertNotIn("HSE", out)

    def test_passes_when_oth_is_within_15_percent_and_ignores_external_units_and_q6(self):
        n = self.n_units()
        ok = int(0.15 * n)                                           # exactly at or below the limit
        a = self.coded("a.csv", oth_in_scope=ok)
        b = self.coded("b.csv", oth_in_scope=0)
        code, out = run(O, ["compute", "--units", self.units, "--key", self.key, "--coder", "claude", a, "--coder", "mistral", b])
        self.assertEqual(code, 0, out)
        self.assertIn("Checkpoint passes", out)

    def test_fires_when_any_coder_is_above_the_threshold(self):
        n = self.n_units()
        over = int(0.15 * n) + 2
        a = self.coded("a.csv", oth_in_scope=0)
        b = self.coded("b.csv", oth_in_scope=over)
        code, out = run(O, ["compute", "--units", self.units, "--key", self.key, "--coder", "claude", a, "--coder", "mistral", b])
        self.assertEqual(code, 1)
        self.assertIn("CHECKPOINT FIRES", out)
        self.assertIn("ABOVE the threshold", out)

    def test_unc_and_none_are_out_of_the_denominator(self):
        n = self.n_units()
        oth = int(0.15 * n)                                          # 15 of 104: 14.4%, passes
        a = self.coded("a.csv", oth_in_scope=oth)
        code, out = run(O, ["compute", "--units", self.units, "--key", self.key, "--coder", "claude", a])
        self.assertEqual(code, 0, out)
        # five units coded UNC leave a denominator of 99: the same 15 OTH are now 15.2% and the checkpoint fires
        b = self.coded("b.csv", oth_in_scope=oth, unc_in_scope=5)
        code, out = run(O, ["compute", "--units", self.units, "--key", self.key, "--coder", "claude", b])
        self.assertEqual(code, 1, out)
        self.assertIn("UNC/NONE/other: 5", out)

    def test_missing_units_stop_the_computation(self):
        a = self.coded("a.csv", drop=5)
        # the dropped rows are at the end of the file; make sure at least one scope unit is missing
        rows = rows_of(a)
        victim = [r for r in self.u if r["answer_id"] in set(self.scope)][0]
        rows = [r for r in rows if not (r["session_id"] == victim["answer_id"] and r["unit_no"] == victim["unit_no"])]
        with open(a, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(COLS)
            w.writerows([[r[c] for c in COLS] for r in rows])
        code, out = run(O, ["compute", "--units", self.units, "--key", self.key, "--coder", "claude", a])
        self.assertEqual(code, 1)
        self.assertIn("not in the files given", out)

    def test_coder_files_can_be_given_in_parts(self):
        full = rows_of(self.coded("full.csv", oth_in_scope=0))
        half = len(full) // 2
        paths = []
        for i, part in enumerate((full[:half], full[half:])):
            p = os.path.join(self.tmp, "part%d.csv" % i)
            with open(p, "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(COLS)
                w.writerows([[r[c] for c in COLS] for r in part])
            paths.append(p)
        code, out = run(O, ["compute", "--units", self.units, "--key", self.key, "--coder", "claude"] + paths)
        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()

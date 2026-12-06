#!/usr/bin/env python3
"""Tests for tools/make_coder_batches.py, on synthetic units shaped like the real build (425 rows:
24 Q2 answers x 6 rows, 24 Q4 answers with 88 units, 24 Q5, 24 Q6, 145 external units). No real data.

Run:  python -m unittest discover -s tools/tests -v        (from the repository root)
Code license: MIT (tools/LICENSE).
"""
import csv
import hashlib
import io
import os
import random
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import make_coder_batches as B  # noqa: E402


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def slurp(path, mode="r"):
    with open(path, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
        return f.read()


def run(argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = B.main(argv)
    return code, buf.getvalue()


class TestBatches(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        answers = []                                   # (session_id, question, number of rows)
        for i in range(24):
            answers.append(("SES-%02d" % i, "Q2", 6))
            answers.append(("SES-%02d" % i, "Q4", 4 if i < 16 else 3))
            answers.append(("SES-%02d" % i, "Q5", 1))
            answers.append(("SES-%02d" % i, "Q6", 1))
        for i in range(1, 146):
            answers.append(("HSE-%03d" % i, "Q4", 1))
        random.Random(3).shuffle(answers)
        ids = random.Random(4).sample(range(100, 1000), len(answers))
        self.units = os.path.join(self.tmp, "units_BLIND.csv")
        self.key = os.path.join(self.tmp, "key.csv")
        with open(self.units, "w", encoding="utf-8", newline="") as fu, open(self.key, "w", encoding="utf-8", newline="") as fk:
            wu, wk = csv.writer(fu, lineterminator="\n"), csv.writer(fk, lineterminator="\n")
            wu.writerow(B.BLIND_COLS)
            wk.writerow(["answer_id", "session_id", "question", "unit_no"])
            for (sid, q, n), i in zip(answers, ids):
                aid = "M%03d" % i
                for no in range(1, n + 1):
                    wu.writerow([aid, q, no, "", "", "text of %s %d" % (aid, no), "full" if q == "Q4" else ""])
                    wk.writerow([aid, sid, q, no])
        self.out = os.path.join(self.tmp, "coding")

    def test_batches_cover_the_file_and_keep_answers_whole(self):
        code, out = run(["batches", "--units", self.units, "--out", self.out])
        self.assertEqual(code, 0, out)
        man = rows_of(os.path.join(self.out, "batches.csv"))
        sizes = [int(m["rows"]) for m in man]
        self.assertEqual(sum(sizes), 425)
        self.assertEqual(len(sizes), 7)
        self.assertTrue(all(55 <= s <= 70 for s in sizes), sizes)
        self.assertEqual(sum(int(m["answers"]) for m in man), 241)
        code, out = run(["check", "--units", self.units, "--out", self.out])
        self.assertEqual(code, 0, out)
        self.assertIn("no answer is split over batches", out)
        # same input, same cut
        run(["batches", "--units", self.units, "--out", os.path.join(self.tmp, "again")])
        self.assertEqual(slurp(os.path.join(self.out, "batches.csv")),
                         slurp(os.path.join(self.tmp, "again", "batches.csv")))

    def test_check_fails_when_a_batch_is_changed(self):
        run(["batches", "--units", self.units, "--out", self.out])
        p = os.path.join(self.out, "batch-02_BLIND.csv")
        rows = rows_of(p)
        with open(p, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(B.BLIND_COLS)
            w.writerows([[r[c] for c in B.BLIND_COLS] for r in rows[1:]])      # one row dropped
        code, out = run(["check", "--units", self.units, "--out", self.out])
        self.assertEqual(code, 1)
        self.assertIn("sha256 differs", out)
        self.assertIn("exactly once and in order", out)

    def test_plan_never_splits_an_answer_and_respects_the_maximum(self):
        spans = B.plan_batches([6, 1, 4, 1, 6, 3, 1, 1, 6, 2, 5, 1], 10)
        self.assertEqual(spans[0][0], 0)
        self.assertEqual(spans[-1][1], 12)
        self.assertTrue(all(b == a2 for (_, b), (a2, _) in zip(spans, spans[1:])))
        sizes = [6, 1, 4, 1, 6, 3, 1, 1, 6, 2, 5, 1]
        self.assertTrue(all(sum(sizes[a:b]) <= 10 for a, b in spans))
        self.assertEqual(B.plan_batches([3, 3], 70), [(0, 2)])

    def test_rows_of_an_answer_must_be_together(self):
        rows = [dict(answer_id="M100"), dict(answer_id="M200"), dict(answer_id="M100")]
        with self.assertRaises(ValueError):
            B.group_answers(rows)

    def test_sample_is_stratified_by_answer_and_reproducible(self):
        code, out = run(["sample", "--units", self.units, "--key", self.key, "--out", self.out])
        self.assertEqual(code, 0, out)
        strata = rows_of(os.path.join(self.out, "author-sample-strata.csv"))
        counts = {}
        for r in strata:
            counts[r["stratum"]] = counts.get(r["stratum"], 0) + 1
        self.assertEqual(counts, {"Q2": 5, "Q4": 5, "Q5": 5, "Q6": 5, "external": 29})
        rows = rows_of(os.path.join(self.out, "author-sample_BLIND.csv"))
        self.assertTrue(80 <= len(rows) <= 95, len(rows))
        self.assertEqual(len({r["answer_id"] for r in rows}), 49)
        # auto seed = first 8 hex digits of the hash of the units file
        want = int(hashlib.sha256(slurp(self.units, "rb")).hexdigest()[:8], 16)
        self.assertIn("seed %d" % want, out)
        # reproducible, and another seed gives another sample
        run(["sample", "--units", self.units, "--key", self.key, "--out", os.path.join(self.tmp, "s2")])
        self.assertEqual(slurp(os.path.join(self.out, "author-sample_BLIND.csv")),
                         slurp(os.path.join(self.tmp, "s2", "author-sample_BLIND.csv")))
        run(["sample", "--units", self.units, "--key", self.key, "--out", os.path.join(self.tmp, "s3"), "--seed", "1"])
        self.assertNotEqual(slurp(os.path.join(self.out, "author-sample_BLIND.csv")),
                            slurp(os.path.join(self.tmp, "s3", "author-sample_BLIND.csv")))
        # the sample holds whole answers; check says so (batches needed for check)
        run(["batches", "--units", self.units, "--out", self.out])
        code, out = run(["check", "--units", self.units, "--out", self.out])
        self.assertEqual(code, 0, out)
        self.assertIn("the sample holds 49 whole answers", out)

    def test_sample_needs_the_key_and_every_answer_in_it(self):
        code, _ = run(["sample", "--units", self.units, "--out", self.out])
        self.assertEqual(code, 2)
        short = os.path.join(self.tmp, "short.csv")
        rows = rows_of(self.key)[10:]
        with open(short, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["answer_id", "session_id", "question", "unit_no"])
            w.writerows([[r["answer_id"], r["session_id"], r["question"], r["unit_no"]] for r in rows])
        code, out = run(["sample", "--units", self.units, "--key", short, "--out", self.out])
        self.assertEqual(code, 1)
        self.assertIn("The key has no entry", out)


if __name__ == "__main__":
    unittest.main()

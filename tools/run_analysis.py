#!/usr/bin/env python3
"""Run the whole analysis with one command: agreement, shares, sensitivity, identity counts, exploratory variables.

Usage (from the repository root):
    python tools/run_analysis.py --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv
    python tools/run_analysis.py --units ... --key ... --publish analysis/results      (only after the author approved)

Runs agreement.py, shares.py, sensitivity.py, identity.py and exploratory.py with the same inputs, in this order,
writes everything they print to summary.txt in --out (default _private/analysis/), and stops at the first failure.
With --publish DIR it copies only the aggregated tables (no unit-level file, no key, no private id) to DIR:
agreement.csv, confusion.csv, category-shares.csv, answer-presence.csv, sensitivity.csv, flag-counts.csv,
identity-counts.csv, exploratory.csv. Nothing is published unless --publish is given.
Code license: MIT (tools/LICENSE).
"""
import argparse
import contextlib
import io
import os
import shutil
import sys

import agreement
import exploratory
import identity
import sensitivity
import shares

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_TABLES = ("agreement.csv", "confusion.csv", "category-shares.csv", "answer-presence.csv",
                 "sensitivity.csv", "flag-counts.csv", "identity-counts.csv", "exploratory.csv")


def steps(a):
    common = ["--units", a.units, "--key", a.key, "--out", a.out]
    if a.outputs:
        common += ["--outputs", a.outputs]
    with_answers = common + (["--answers", a.answers] if a.answers else [])
    with_lenient = common + (["--lenient", a.lenient] if a.lenient else []) + (["--judge2", a.judge2] if a.judge2 else [])
    return [("agreement", agreement.main, common), ("shares", shares.main, with_answers),
            ("sensitivity", sensitivity.main, common), ("identity", identity.main, with_lenient),
            ("exploratory", exploratory.main, with_answers)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--units", required=True)
    ap.add_argument("--key", required=True)
    ap.add_argument("--out", default=os.path.join(ROOT, "_private", "analysis"))
    ap.add_argument("--outputs", default=None, help="the coders' folder (default: analysis/coding/outputs)")
    ap.add_argument("--answers", default=None, help="the private answers file (default of shares.py)")
    ap.add_argument("--lenient", default=None, help="the folder of the lenient files (default of identity.py)")
    ap.add_argument("--judge2", default=None, help="folder with the second judge's two filled sheets (decision D9)")
    ap.add_argument("--publish", default=None, help="copy the aggregated tables to this folder")
    a = ap.parse_args(argv)

    log = []
    for name, fn, args in steps(a):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = fn(args)
        text = buf.getvalue()
        log.append("=== %s ===\n%s" % (name, text))
        print("=== %s ===\n%s" % (name, text), end="")
        if code != 0:
            print("STOPPED: %s failed" % name)
            break
    else:
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, "summary.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(log))
        if a.publish:
            os.makedirs(a.publish, exist_ok=True)
            for t in PUBLIC_TABLES:
                shutil.copyfile(os.path.join(a.out, t), os.path.join(a.publish, t))
            print("Published %d aggregated tables to %s" % (len(PUBLIC_TABLES), a.publish))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())

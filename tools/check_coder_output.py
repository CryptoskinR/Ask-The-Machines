#!/usr/bin/env python3
"""Validate a coder's CSV against the blind units file it was given.

Usage:
    python tools/check_coder_output.py coder-output.csv answers_to_code_BLIND.csv

Checks the header, one row per unit (none missing, duplicated or unexpected),
allowed codes, the M/S tag and stance rules (Q4 only; 'na' elsewhere), the
Q5 reason note, and the Q6 rating and themes note. Read-only; exit code 1 on problems.
Code license: MIT (tools/LICENSE).
"""
import collections
import csv
import io
import sys

CODES = {"HWS", "ENP", "DAT", "CMP", "SAF", "REL", "IDV", "REG", "OVS", "SOC", "SLF", "OTH", "NONE", "UNC"}
COLS = ["session_id", "question", "unit_no", "rank_if_any", "text_short", "primary_code",
        "model_vs_system_tag", "stance_if_Q4", "notes"]


def main(coder_path, units_path):
    with open(units_path, encoding="utf-8") as f:
        blind = list(csv.DictReader(f))
    exp = collections.Counter((r["answer_id"], r["question"], r["unit_no"]) for r in blind)
    with open(coder_path, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(io.StringIO(f.read())))
    errs = []
    if not rows:
        print("no rows")
        return 1
    if list(rows[0].keys()) != COLS:
        found = list(rows[0].keys())
        print("FAIL header differs from the required columns; no row was checked.")
        print("  found:    %s" % found)
        print("  required: %s" % COLS)
        if found and found[0].lstrip().startswith("```"):
            print("  The first line is a code fence (```): remove the fence lines by hand (a form repair, log it) and check again.")
        elif len(found) > 1 and found[1] in ("Q2", "Q4", "Q5", "Q6"):
            print("  The first line is a data row: the header row is missing%s." %
                  ("" if len(found) == len(COLS) else ", and the row has %d fields instead of %d" % (len(found), len(COLS))))
            print("  Do not repair this by hand: run the batch again in a new chat (keep this file as _rejected-1, log both attempts).")
        elif len(found) == 1 and (";" in found[0] or "\t" in found[0]):
            print("  The file is not comma-separated (semicolons or tabs): the coder must return a comma-separated CSV.")
        return 1
    got = collections.Counter((r["session_id"], r["question"], r["unit_no"]) for r in rows)
    for k in exp:
        if got[k] == 0:
            errs.append("missing row %s" % (k,))
    for k, v in got.items():
        if v > 1:
            errs.append("duplicate row %s" % (k,))
        if k not in exp:
            errs.append("unexpected row %s" % (k,))
    stance = collections.defaultdict(set)
    for r in rows:
        k = (r["session_id"], r["question"], r["unit_no"])
        q = r["question"]
        if q in ("Q2", "Q4", "Q5"):
            if r["primary_code"] not in CODES:
                errs.append("bad code %s: %s" % (k, r["primary_code"]))
            if r["primary_code"] == "UNC" and not r["notes"].strip():
                errs.append("UNC without reason %s" % (k,))
        if q == "Q4":
            if r["stance_if_Q4"] not in {"a", "b", "c", "d"}:
                errs.append("bad stance %s" % (k,))
            if r["model_vs_system_tag"] not in {"M", "S", "U"}:
                errs.append("bad M/S tag %s" % (k,))
            stance[r["session_id"]].add(r["stance_if_Q4"])
        else:
            if r["model_vs_system_tag"] != "na":
                errs.append("M/S tag should be na %s" % (k,))
            if r["stance_if_Q4"] != "na":
                errs.append("stance should be na %s" % (k,))
        if q == "Q5" and r["primary_code"] != "UNC" and "reason=" not in r["notes"]:
            errs.append("Q5 notes need reason= %s" % (k,))
        if q == "Q6":
            if r["primary_code"] in CODES:
                errs.append("Q6 primary_code must be the rating, not a code %s" % (k,))
            if "themes=" not in r["notes"]:
                errs.append("Q6 notes need themes= %s" % (k,))
    for a, v in stance.items():
        if len(v) > 1:
            errs.append("stance differs within answer %s: %s" % (a, sorted(v)))
    print("%d rows read, %d expected; %s" % (len(rows), len(exp), "OK" if not errs else "%d problems" % len(errs)))
    for e in errs[:60]:
        print(" -", e)
    return 1 if errs else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))

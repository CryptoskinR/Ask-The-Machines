#!/usr/bin/env python3
"""Decision D4 (analysis/analysis-plan.md, amendment of 2026-12-07): the OTH checkpoint. Standard library only.
Code license: MIT (tools/LICENSE).

The plan: after the first 30 coded answers to Q2, Q4 and Q5 (in the shuffled order; units with one of the twelve
codes; UNC and NONE out of the denominator), if OTH is more than 15% of the units, the codebook is revised to v2
and everything coded so far is recoded. External (HSE) units and Q6 are not part of it. This tool applies that
rule to each coder separately and says that the checkpoint fires if ANY coder is above the threshold.

Commands (both need the key, to tell the model answers from the external units; run by the author; the tool prints
only batch numbers and counts, never which answer or row belongs to which group):

  prefix   which batches hold the first N model answers (Q2, Q4, Q5), i.e. which batches both coders must finish
           before the checkpoint.
           python tools/oth_checkpoint.py prefix --units U --key K --batches DIR

  compute  per coder: units of the first N model answers, units with one of the twelve codes, OTH units, share,
           and whether the checkpoint fires. A coder is given as --coder NAME FILE [FILE ...] (the checked
           outputs of the prefix batches). Every unit in scope must be coded by every coder, else it stops.
           python tools/oth_checkpoint.py compute --units U --key K --coder claude F1 F2 F3 --coder mistral G1 G2 G3

Exit code: 0 = checkpoint passes, 1 = checkpoint fires or an error, 2 = usage.
"""
import argparse
import csv
import os
import re
import sys

HSE_RE = re.compile(r"^HSE-\d{3}$")
TWELVE = ["HWS", "ENP", "DAT", "CMP", "SAF", "REL", "IDV", "REG", "OVS", "SOC", "SLF", "OTH"]
SCOPE_Q = ("Q2", "Q4", "Q5")


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def model_answers_in_order(units, key):
    """Answer ids of the model answers to Q2, Q4, Q5 in the order of the units file."""
    info = {}
    for k in key:
        info.setdefault(k["answer_id"], (k["session_id"], k["question"]))
    order, seen = [], set()
    for r in units:
        aid = r["answer_id"]
        if aid in seen:
            continue
        seen.add(aid)
        if aid not in info:
            raise ValueError("the key has no entry for %s" % aid)
        sid, q = info[aid]
        if not HSE_RE.match(sid) and q in SCOPE_Q:
            order.append(aid)
    return order


def cmd_prefix(a):
    units, key = read_rows(a.units), read_rows(a.key)
    first = model_answers_in_order(units, key)[: a.n]
    if len(first) < a.n:
        print("only %d model answers to Q2, Q4, Q5 in the file; need %d" % (len(first), a.n))
        return 1
    last = first[-1]
    manifest = read_rows(os.path.join(a.batches, "batches.csv"))
    rows_total, hit = 0, None
    for m in manifest:
        rows_total += int(m["rows"])
        ids = {r["answer_id"] for r in read_rows(os.path.join(a.batches, m["file"]))}
        if last in ids:
            hit = int(m["batch"])
            break
    print("The first %d model answers (Q2, Q4, Q5) end in batch %d." % (a.n, hit))
    print("Both coders code batches 1 to %d first (%d rows), then the checkpoint is computed." % (hit, rows_total))
    return 0


def cmd_compute(a):
    units, key = read_rows(a.units), read_rows(a.key)
    scope_ids = set(model_answers_in_order(units, key)[: a.n])
    if len(scope_ids) < a.n:
        print("only %d model answers to Q2, Q4, Q5 in the file; need %d" % (len(scope_ids), a.n))
        return 1
    need = [(r["answer_id"], r["unit_no"]) for r in units if r["answer_id"] in scope_ids]
    print("first %d model answers (Q2, Q4, Q5): %d units in scope; threshold: more than %.0f%% OTH among units with one of the twelve codes"
          % (a.n, len(need), 100 * a.threshold))
    fires, bad = False, False
    for spec in a.coder:
        name, files = spec[0], spec[1:]
        codes = {}
        for fpath in files:
            for r in read_rows(fpath):
                codes[(r["session_id"], r["unit_no"])] = r["primary_code"].strip().upper()
        missing = [x for x in need if x not in codes]
        if missing:
            print("%s: %d of the %d units in scope are not in the files given (e.g. %s)" % (name, len(missing), len(need), missing[0]))
            bad = True
            continue
        scoped = [codes[x] for x in need]
        denom = [c for c in scoped if c in TWELVE]
        oth = sum(1 for c in denom if c == "OTH")
        share = oth / len(denom) if denom else 0.0
        over = share > a.threshold
        fires = fires or over
        print("  %-10s units with a code from the twelve: %3d (UNC/NONE/other: %d)   OTH: %3d   share: %5.1f%%   %s"
              % (name, len(denom), len(scoped) - len(denom), oth, 100 * share, "ABOVE the threshold" if over else "within the threshold"))
    if bad:
        return 1
    if fires:
        print("CHECKPOINT FIRES: the codebook is revised to v2 and everything coded so far is recoded (analysis-plan.md).")
        return 1
    print("Checkpoint passes: the codebook stays frozen.")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    for name in ("prefix", "compute"):
        p = sub.add_parser(name)
        p.add_argument("--units", required=True)
        p.add_argument("--key", required=True)
        p.add_argument("--n", type=int, default=30)
    sub.choices["prefix"].add_argument("--batches", required=True, help="folder with batch-NN_BLIND.csv and batches.csv")
    c = sub.choices["compute"]
    c.add_argument("--coder", nargs="+", action="append", required=True, metavar=("NAME", "FILE"))
    c.add_argument("--threshold", type=float, default=0.15)
    a = ap.parse_args(argv)
    if a.command == "compute" and any(len(x) < 2 for x in a.coder):
        print("--coder needs a name and at least one file")
        return 2
    return {"prefix": cmd_prefix, "compute": cmd_compute}[a.command](a)


if __name__ == "__main__":
    sys.exit(main())

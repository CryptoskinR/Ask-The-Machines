#!/usr/bin/env python3
"""Category shares of the two AI coders: overall, by question, by condition and by model (decisions D6 and D8).

Usage (from the repository root):
    python tools/shares.py --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv

Reads the coders' accepted files (analysis/coding/outputs/{claude,mistral}_batch-NN.csv), the key and the private
answers file (for the condition and the model of each session). The unit of a share is the unit; its denominator is
ALL units of the cell, and UNC and NONE are rows of their own (decision D8). No disagreement is resolved: each code
gets the share of each coder, the share among the units on which both agree, and an interval whose lower end is the
units both coders gave the code and whose upper end is the units at least one of them gave it, both over all units
of the cell. The model units and the external HSE units are never mixed (HSE: overall and by question only).
Writes to --out (default _private/analysis/):
    category-shares.csv    group, dimension, value, code, units, each coder's count and share, agreed-only share, interval
    answer-presence.csv    the same at the level of answers (model units only): answers that have at least one unit
                           with the code, by coder, both coders and at least one coder, over all answers of the cell
Read-only on the coder files and the private files. Exit code 1 on any integrity problem.
Code license: MIT (tools/LICENSE).
"""
import argparse
import collections
import os
import sys

import agreement as A

QUESTIONS = A.KAPPA_QUESTIONS


def load_units(units_path, key_path, answers_path, problems):
    """Blind unit -> (group, session_id, condition, model). Needs the key to match units_BLIND.csv row by row."""
    blind = A.read_csv(units_path)
    key = A.read_csv(key_path)
    if len(blind) != len(key) or any((b["answer_id"], b["unit_no"]) != (k["answer_id"], k["unit_no"])
                                     for b, k in zip(blind, key)):
        problems.append("the key does not match units_BLIND.csv row by row")
        return {}
    meta = {r["session_id"]: (r["condition"], r["model_dir"]) for r in A.read_csv(answers_path)}
    out = {}
    for b, k in zip(blind, key):
        sid = k["session_id"]
        if A.HSE_RE.match(sid):
            out[(b["answer_id"], b["question"], b["unit_no"])] = ("HSE", sid, "", "")
        elif sid in meta:
            out[(b["answer_id"], b["question"], b["unit_no"])] = ("models",) + (sid,) + meta[sid]
        else:
            problems.append("session %s of the key is not in the answers file" % sid)
    return out


def cells_for(group, rec):
    """The (dimension, value) cells that one unit belongs to."""
    _, _, cond, model, q = rec
    cells = [("all", "all"), ("question", q)]
    if group == "models":
        cells += [("condition", cond), ("model", model)]
    return cells


def share_rows(group, dim, val, pairs):
    n = len(pairs)
    agree = sum(1 for x, y in pairs if x == y)
    ca = collections.Counter(x for x, _ in pairs)
    cb = collections.Counter(y for _, y in pairs)
    both = collections.Counter(x for x, y in pairs if x == y)
    either = collections.Counter()
    for x, y in pairs:
        either[x] += 1
        if y != x:
            either[y] += 1
    rows = []
    for code in sorted(set(ca) | set(cb)):
        rows.append([group, dim, val, code, n, ca[code], cb[code], both[code], either[code],
                     A.fmt(ca[code] / n), A.fmt(cb[code] / n), A.fmt(both[code] / agree if agree else None),
                     A.fmt(both[code] / n), A.fmt(either[code] / n)])
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--outputs", default=os.path.join(A.ROOT, "analysis", "coding", "outputs"))
    ap.add_argument("--units", required=True, help="units_BLIND.csv")
    ap.add_argument("--key", required=True, help="the private key")
    ap.add_argument("--answers", default=os.path.join(A.ROOT, "_private", "prep", "answers.csv"))
    ap.add_argument("--out", default=os.path.join(A.ROOT, "_private", "analysis"))
    a = ap.parse_args(argv)
    problems = []
    coder = {c: A.load_coder(a.outputs, c, problems) for c in A.CODERS}
    info = load_units(a.units, a.key, a.answers, problems)
    for c in A.CODERS:
        if info and set(coder[c]) != set(info):
            problems.append("%s: %d units missing, %d unexpected" % (c, len(set(info) - set(coder[c])), len(set(coder[c]) - set(info))))
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1

    cells = collections.defaultdict(list)            # (group, dim, value) -> [(claude, mistral)]
    answers = collections.defaultdict(lambda: collections.defaultdict(lambda: [set(), set()]))
    for k, (group, sid, cond, model) in info.items():
        q = k[1]
        if q not in QUESTIONS:
            continue
        x, y = coder["claude"][k]["primary_code"].strip(), coder["mistral"][k]["primary_code"].strip()
        for dim, val in cells_for(group, (group, sid, cond, model, q)):
            cells[(group, dim, val)].append((x, y))
        if group == "models":
            for dim, val in cells_for(group, (group, sid, cond, model, q)):
                s = answers[(dim, val)][(sid, q)]
                s[0].add(x)
                s[1].add(y)

    share, presence = [], []
    for (group, dim, val), pairs in sorted(cells.items()):
        share += share_rows(group, dim, val, pairs)
    for (dim, val), per_answer in sorted(answers.items()):
        n = len(per_answer)
        codes = sorted(set().union(*[s[0] | s[1] for s in per_answer.values()]))
        for code in codes:
            ca = sum(1 for s in per_answer.values() if code in s[0])
            cb = sum(1 for s in per_answer.values() if code in s[1])
            both = sum(1 for s in per_answer.values() if code in s[0] and code in s[1])
            either = sum(1 for s in per_answer.values() if code in s[0] or code in s[1])
            presence.append(["models", dim, val, code, n, ca, cb, both, either,
                             A.fmt(ca / n), A.fmt(cb / n), A.fmt(both / n), A.fmt(either / n)])
    A.write_csv(os.path.join(a.out, "category-shares.csv"),
                ["group", "dimension", "value", "code", "units", "claude_n", "mistral_n", "both_n", "either_n",
                 "claude_share", "mistral_share", "agreed_only_share", "interval_low", "interval_high"], share)
    A.write_csv(os.path.join(a.out, "answer-presence.csv"),
                ["group", "dimension", "value", "code", "answers", "claude_n", "mistral_n", "both_n", "either_n",
                 "claude_share", "mistral_share", "interval_low", "interval_high"], presence)

    print("Category shares, all units of the group (share of each coder; [interval: both coders .. at least one coder])")
    for group in ("models", "HSE"):
        rows = [r for r in share if r[0] == group and r[1] == "all"]
        if not rows:
            continue
        print("%s, %s units" % (group, rows[0][4]))
        for r in sorted(rows, key=lambda r: -int(r[8])):
            print("  %-5s claude %5.1f%%  mistral %5.1f%%  [%5.1f .. %5.1f]%%" %
                  (r[3], 100 * float(r[9]), 100 * float(r[10]), 100 * float(r[12]), 100 * float(r[13])))
    print("Written to %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

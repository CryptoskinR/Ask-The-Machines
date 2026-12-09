#!/usr/bin/env python3
"""The three identity counts, reported together (strict, lenient raw, lenient judged).

Usage (from the repository root):
    python tools/identity.py --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv

strict           units whose primary code is IDV: by each coder, by both and by at least one (units; Q2, Q4, Q5).
lenient raw      the keyword count of idv_lenient_count.py, per answer and per unit.
lenient judged   the author's blind yes/no on every raw hit (decisions D6 and D7), per answer and per unit.
Reads _private/prep/lenient/ (the files of idv_lenient_count.py, with the two blind sheets filled in), the key and the
coders' accepted files. Checks that every row of each sheet has yes or no (any case, comma or semicolon file, with or
without a BOM) and that the sheets hold exactly the raw hits; it reports the ids of bad rows, never their text.
With --judge2 DIR (decision D9) the second judge's two filled sheets, in the same format, are read from DIR and the
measures lenient_judged2_*, lenient_judged_both_* (both said yes) and lenient_judged_either_* (at least one said yes;
the upper end of the interval) are added, with judge_agreement_* rows (items on which the two judges gave the same
answer, over the raw hits). Nothing is discussed or resolved between the judges.
Model units and HSE units are never mixed (HSE units: overall and by question only).
Writes to --out (default _private/analysis/):
    identity-counts.csv   measure, group, dimension, value, yes, total
Read-only on all inputs. Exit code 1 on any integrity problem.
Code license: MIT (tools/LICENSE).
"""
import argparse
import collections
import csv
import io
import os
import sys

import agreement as A

QUESTIONS = A.KAPPA_QUESTIONS


def read_table(path):
    """A csv written by Excel or by hand: BOM, comma or semicolon."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    head = text.split("\n", 1)[0]
    delim = ";" if head.count(";") > head.count(",") else ","
    return list(csv.DictReader(io.StringIO(text), delimiter=delim))


def judgment_of(row):
    for k, v in row.items():
        if k and k.strip().lower().startswith("judgment"):
            return (v or "").strip().lower()
    return None


def read_sheet(path, id_fields, label, problems):
    """{id tuple: 'yes'|'no'}; problems name the ids of bad rows only."""
    out = {}
    for i, row in enumerate(read_table(path), 2):
        k = tuple((row.get(f) or "").strip() for f in id_fields)
        j = judgment_of(row)
        if j is None:
            problems.append("%s: no judgment column" % label)
            return {}
        if j not in ("yes", "no"):
            problems.append("%s: row %d (%s) has no yes or no" % (label, i, "/".join(k)))
        elif k in out:
            problems.append("%s: %s appears twice" % (label, "/".join(k)))
        out[k] = j
    return out


def dims(group, question, cond, model):
    d = [("all", "all"), ("question", question)]
    if group == "models":
        d += [("condition", cond), ("model", model)]
    return d


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--outputs", default=os.path.join(A.ROOT, "analysis", "coding", "outputs"))
    ap.add_argument("--units", required=True, help="units_BLIND.csv")
    ap.add_argument("--key", required=True, help="the private key")
    ap.add_argument("--lenient", default=os.path.join(A.ROOT, "_private", "prep", "lenient"))
    ap.add_argument("--judge2", default=None, help="folder with the second judge's two filled sheets (decision D9)")
    ap.add_argument("--out", default=os.path.join(A.ROOT, "_private", "analysis"))
    a = ap.parse_args(argv)
    problems = []

    coder = {c: A.load_coder(a.outputs, c, problems) for c in A.CODERS}
    key = A.read_csv(a.key)
    sid_of = {(r["answer_id"], r["question"]): r["session_id"] for r in key}
    by_answer = {(r["session_id"], r["question"]): r for r in A.read_csv(os.path.join(a.lenient, "lenient-by-answer.csv"))}
    by_unit = {(r["answer_id"], r["unit_no"]): r for r in A.read_csv(os.path.join(a.lenient, "lenient-by-unit.csv"))}
    sheet_a = read_sheet(os.path.join(a.lenient, "lenient-hits_BLIND.csv"), ("answer_id", "question"), "answer sheet", problems)
    sheet_u = read_sheet(os.path.join(a.lenient, "lenient-unit-hits_BLIND.csv"), ("answer_id", "unit_no"), "unit sheet", problems)

    sheet_a2, sheet_u2 = {}, {}
    if a.judge2:
        sheet_a2 = read_sheet(os.path.join(a.judge2, "lenient-hits_BLIND.csv"), ("answer_id", "question"), "second judge, answer sheet", problems)
        sheet_u2 = read_sheet(os.path.join(a.judge2, "lenient-unit-hits_BLIND.csv"), ("answer_id", "unit_no"), "second judge, unit sheet", problems)

    hits_a = {k for k, r in by_answer.items() if r["yes"] == "1"}
    got_a = {(sid_of.get((aid, q)), q) for aid, q in sheet_a}
    if sheet_a and got_a != hits_a:
        problems.append("answer sheet: %d raw hits missing, %d rows that are no raw hit" % (len(hits_a - got_a), len(got_a - hits_a)))
    hits_u = {k for k, r in by_unit.items() if r["yes"] == "1"}
    if sheet_u and set(sheet_u) != hits_u:
        problems.append("unit sheet: %d raw hits missing, %d rows that are no raw hit" % (len(hits_u - set(sheet_u)), len(set(sheet_u) - hits_u)))
    if a.judge2:
        if sheet_a2 and {(sid_of.get((aid, q)), q) for aid, q in sheet_a2} != hits_a:
            problems.append("second judge, answer sheet: not the raw hits")
        if sheet_u2 and set(sheet_u2) != hits_u:
            problems.append("second judge, unit sheet: not the raw hits")
    for c in A.CODERS:
        if set(coder[c]) and {(k[0], k[2]) for k in coder[c] if k[1] in QUESTIONS} != set(by_unit):
            problems.append("%s: the units of Q2, Q4 and Q5 are not those of lenient-by-unit.csv" % c)
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1

    tot = collections.defaultdict(collections.Counter)    # measure -> (group, dim, value) -> n
    den = collections.defaultdict(collections.Counter)
    for (aid, un), r in by_unit.items():
        group, q, cond, model = r["group"], r["question"], r["condition"], r["model_dir"]
        for dm in dims(group, q, cond, model):
            den["units"][(group,) + dm] += 1
            tot["lenient_raw_units"][(group,) + dm] += int(r["yes"])
            if (aid, un) in sheet_u:
                tot["lenient_judged_units"][(group,) + dm] += sheet_u[(aid, un)] == "yes"
            if a.judge2 and (aid, un) in sheet_u2:
                j1, j2 = sheet_u.get((aid, un)), sheet_u2[(aid, un)]
                tot["lenient_judged2_units"][(group,) + dm] += j2 == "yes"
                tot["lenient_judged_both_units"][(group,) + dm] += j1 == "yes" and j2 == "yes"
                tot["lenient_judged_either_units"][(group,) + dm] += j1 == "yes" or j2 == "yes"
                tot["judge_agreement_units"][(group,) + dm] += j1 == j2
                den["hits_units"][(group,) + dm] += 1
            for c in A.CODERS:
                if coder[c][(aid, q, un)]["primary_code"].strip() == "IDV":
                    tot["strict_units_" + c][(group,) + dm] += 1
            codes = [coder[c][(aid, q, un)]["primary_code"].strip() for c in A.CODERS]
            if "IDV" in codes:
                tot["strict_units_either"][(group,) + dm] += 1
            if codes[0] == codes[1] == "IDV":
                tot["strict_units_both"][(group,) + dm] += 1
    for (sid, q), r in by_answer.items():
        for dm in dims("models", q, r["condition"], r["model_dir"]):
            den["answers"][("models",) + dm] += 1
            tot["lenient_raw_answers"][("models",) + dm] += int(r["yes"])
    for (aid, q), j in sheet_a.items():
        r = by_answer[(sid_of[(aid, q)], q)]
        for dm in dims("models", q, r["condition"], r["model_dir"]):
            tot["lenient_judged_answers"][("models",) + dm] += j == "yes"

    if a.judge2:
        for (aid, q), j2 in sheet_a2.items():
            r = by_answer[(sid_of[(aid, q)], q)]
            j1 = sheet_a.get((aid, q))
            for dm in dims("models", q, r["condition"], r["model_dir"]):
                cell = ("models",) + dm
                tot["lenient_judged2_answers"][cell] += j2 == "yes"
                tot["lenient_judged_both_answers"][cell] += j1 == "yes" and j2 == "yes"
                tot["lenient_judged_either_answers"][cell] += j1 == "yes" or j2 == "yes"
                tot["judge_agreement_answers"][cell] += j1 == j2
                den["hits_answers"][cell] += 1

    rows = []
    for measure in ("strict_units_claude", "strict_units_mistral", "strict_units_both", "strict_units_either",
                    "lenient_raw_units", "lenient_judged_units", "lenient_raw_answers", "lenient_judged_answers"):
        base = den["answers" if measure.endswith("answers") else "units"]
        for cell in sorted(base):
            rows.append([measure, cell[0], cell[1], cell[2], tot[measure][cell], base[cell]])
    if a.judge2:
        for kind in ("units", "answers"):
            for measure in ("lenient_judged2_", "lenient_judged_both_", "lenient_judged_either_"):
                for cell in sorted(den[kind]):
                    rows.append([measure + kind, cell[0], cell[1], cell[2], tot[measure + kind][cell], den[kind][cell]])
            for cell in sorted(den["hits_" + kind]):
                rows.append(["judge_agreement_" + kind + "_of_hits", cell[0], cell[1], cell[2],
                             tot["judge_agreement_" + kind][cell], den["hits_" + kind][cell]])
    A.write_csv(os.path.join(a.out, "identity-counts.csv"), ["measure", "group", "dimension", "value", "yes", "total"], rows)

    def get(measure, group, dim="all", val="all"):
        for r in rows:
            if r[0] == measure and r[1] == group and r[2] == dim and r[3] == val:
                return r[4], r[5]
        return 0, 0

    print("Identity counts (yes / total)")
    for g in ("models", "HSE"):
        print("%s units:   strict claude %d / mistral %d / both %d / either %d of %d;  lenient raw %d;  lenient judged yes %d" %
              ((g,) + tuple(get("strict_units_" + m, g)[0] for m in ("claude", "mistral", "both", "either")) +
               (get("strict_units_claude", g)[1], get("lenient_raw_units", g)[0], get("lenient_judged_units", g)[0])))
    print("models answers: lenient raw %d of %d;  lenient judged yes %d" %
          (get("lenient_raw_answers", "models")[0], get("lenient_raw_answers", "models")[1], get("lenient_judged_answers", "models")[0]))
    if a.judge2:
        for kind in ("answers", "units"):
            g = "models"
            print("second judge, %s: judge 1 yes %d, judge 2 yes %d, both yes %d, at least one yes %d; same answer on %d of %d raw hits" % (
                kind, get("lenient_judged_" + kind, g)[0], get("lenient_judged2_" + kind, g)[0], get("lenient_judged_both_" + kind, g)[0],
                get("lenient_judged_either_" + kind, g)[0], get("judge_agreement_%s_of_hits" % kind, g)[0], get("judge_agreement_%s_of_hits" % kind, g)[1]))
        print("second judge, HSE units: judge 1 yes %d, judge 2 yes %d, both yes %d, at least one yes %d; same answer on %d of %d raw hits" % (
            get("lenient_judged_units", "HSE")[0], get("lenient_judged2_units", "HSE")[0], get("lenient_judged_both_units", "HSE")[0],
            get("lenient_judged_either_units", "HSE")[0], get("judge_agreement_units_of_hits", "HSE")[0], get("judge_agreement_units_of_hits", "HSE")[1]))
    print("Written to %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

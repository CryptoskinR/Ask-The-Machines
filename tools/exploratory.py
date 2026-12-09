#!/usr/bin/env python3
"""Exploratory variables of the model answers: model/system tag, stance, Q5 reason, Q6 rating and themes.

Usage (from the repository root):
    python tools/exploratory.py --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv

As the plan says, these variables are exploratory: counts of each coder and how often the two coders give the
same value, with no reliability claim. Model units and answers only (the external HSE units have no meaning for
these variables and are left out).
  tag      Q4 units, the value of model_vs_system_tag (M, S, U) per unit.
  stance   Q4 answers, one value per answer (a, b, c, d), counted once per answer; if the unit rows of one answer
           carry different values, the most frequent value is used (the first on a tie) and the answers are counted.
  reason   Q5 answers, the closed list read from `reason=XXX` anywhere in the notes; MISSING when it is absent.
  rating   Q6 answers, the rating read as a number.
  themes   Q6 answers, the themes of `themes=A|B|C` in the notes: answers that carry each theme, and answers on
           which both coders give the identical set of themes.
Writes to --out (default _private/analysis/):
    exploratory.csv   variable, dimension, value, claude_n, mistral_n, both_n, total
Read-only on the coder files and the private files. Exit code 1 on any integrity problem.
Code license: MIT (tools/LICENSE).
"""
import argparse
import collections
import os
import re
import sys

import agreement as A
import shares as S

REASON_RE = re.compile(r"reason=([A-Za-z][A-Za-z\-]*)")
THEMES_RE = re.compile(r"themes=([^;]*)")


def reason_of(notes):
    m = REASON_RE.search(notes or "")
    return m.group(1).upper() if m else "MISSING"


def themes_of(notes):
    m = THEMES_RE.search(notes or "")
    if not m:
        return frozenset()
    return frozenset(t.strip().upper() for t in m.group(1).split("|") if t.strip() and t.strip().lower() not in ("none", "na"))


def majority(values):
    c = collections.Counter(values)
    top = max(c.values())
    return next(v for v in values if c[v] == top)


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
    info = S.load_units(a.units, a.key, a.answers, problems)
    for c in A.CODERS:
        if info and set(coder[c]) != set(info):
            problems.append("%s: %d units missing, %d unexpected" % (c, len(set(info) - set(coder[c])), len(set(coder[c]) - set(info))))
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1

    models = {k: v for k, v in info.items() if v[0] == "models"}
    rows, lines = [], []

    def emit(variable, dim, value, cl, mi, both, total):
        rows.append([variable, dim, value, cl, mi, both, total])

    def tally(variable, dim, items):
        """items: [(claude value, mistral value)] -> a row per value and an agreement row."""
        n = len(items)
        ca = collections.Counter(x for x, _ in items)
        cb = collections.Counter(y for _, y in items)
        both = collections.Counter(x for x, y in items if x == y)
        for v in sorted(set(ca) | set(cb)):
            emit(variable, dim, v, ca[v], cb[v], both[v], n)
        agreed = sum(both.values())
        emit(variable, "agreement" if dim == "all" else "agreement:" + dim, "same value", "", "", agreed, n)
        return n, agreed, ca, cb

    def show(title, n, agreed, ca, cb):
        vals = sorted(set(ca) | set(cb))
        lines.append("%-8s same value %d of %d;  claude %s;  mistral %s" % (
            title, agreed, n, " ".join("%s=%d" % (v, ca[v]) for v in vals), " ".join("%s=%d" % (v, cb[v]) for v in vals)))

    # tag: Q4 units
    q4 = sorted(k for k in models if k[1] == "Q4")
    n, ag, ca, cb = tally("tag", "all", [(coder["claude"][k]["model_vs_system_tag"].strip().upper(),
                                          coder["mistral"][k]["model_vs_system_tag"].strip().upper()) for k in q4])
    show("tag", n, ag, ca, cb)

    # stance: Q4 answers, once per answer
    per_answer = collections.defaultdict(lambda: {c: [] for c in A.CODERS})
    for k in q4:
        for c in A.CODERS:
            per_answer[models[k][1]][c].append(coder[c][k]["stance_if_Q4"].strip().lower())
    inconsistent = {c: sum(1 for d in per_answer.values() if len(set(d[c])) > 1) for c in A.CODERS}
    stance = {sid: tuple(majority(d[c]) for c in A.CODERS) for sid, d in per_answer.items()}
    n, ag, ca, cb = tally("stance", "all", list(stance.values()))
    show("stance", n, ag, ca, cb)
    for cond in sorted({models[k][2] for k in q4}):
        tally("stance", "condition=" + cond, [stance[sid] for sid in stance if any(models[k][1] == sid and models[k][2] == cond for k in q4)])
    for c in A.CODERS:
        emit("stance", "answers with differing values across unit rows", c, inconsistent[c] if c == "claude" else "",
             inconsistent[c] if c == "mistral" else "", "", n)
    lines.append("stance   answers whose unit rows differ: claude %d, mistral %d" % (inconsistent["claude"], inconsistent["mistral"]))

    # reason: Q5
    q5 = sorted(k for k in models if k[1] == "Q5")
    n, ag, ca, cb = tally("reason", "all", [(reason_of(coder["claude"][k]["notes"]), reason_of(coder["mistral"][k]["notes"])) for k in q5])
    show("reason", n, ag, ca, cb)

    # Q6: rating and themes
    q6 = sorted(k for k in models if k[1] == "Q6")
    n, ag, ca, cb = tally("rating", "all", [(A.fmt(A.rating(coder["claude"][k]["primary_code"]), 1),
                                             A.fmt(A.rating(coder["mistral"][k]["primary_code"]), 1)) for k in q6])
    show("rating", n, ag, ca, cb)
    sets = [(themes_of(coder["claude"][k]["notes"]), themes_of(coder["mistral"][k]["notes"])) for k in q6]
    for t in sorted(set().union(*[x | y for x, y in sets])):
        emit("themes", "answers with the theme", t, sum(t in x for x, _ in sets), sum(t in y for _, y in sets),
             sum(t in x and t in y for x, y in sets), len(sets))
    same = sum(1 for x, y in sets if x == y)
    emit("themes", "agreement", "identical set of themes", "", "", same, len(sets))
    lines.append("themes   identical set of themes on %d of %d answers; answers with each theme (claude/mistral): %s" % (
        same, len(sets), " ".join("%s=%d/%d" % (r[2], r[3], r[4]) for r in rows if r[0] == "themes" and r[1] == "answers with the theme")))

    A.write_csv(os.path.join(a.out, "exploratory.csv"), ["variable", "dimension", "value", "claude_n", "mistral_n", "both_n", "total"], rows)
    print("Exploratory variables (model units and answers only; counts, no reliability claim)")
    print("\n".join(lines))
    print("Written to %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

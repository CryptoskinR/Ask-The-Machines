#!/usr/bin/env python3
"""The two pre-registered sensitivity analyses of the analysis plan: flag I1 and flag cyber.

Usage (from the repository root):
    python tools/sensitivity.py --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv

I1:    units a coder coded HWS and flagged I1 (the head noun is perception, sensing or state estimation, qualified by
       uncertainty, calibration or confidence) are recoded REL; the category shares are given both ways.
cyber: units a coder coded SAF and flagged cyber (generic cybersecurity or anti-hijacking as the basis) are shown
       separately, as the label SAF-cyber.
A flag is the first item of the coder's notes (codebook S7); it never changes the coder's code. Each coder's own
flags are used. The shares, the agreed-only share and the interval are those of decision D8, computed on the
recoded labels (a unit counts as agreed only if both coders give it the same label). Model units and HSE units
are never mixed. Q2, Q4 and Q5 units only.
Writes to --out (default _private/analysis/):
    sensitivity.csv   group, variant, code, units, counts and shares of each coder, agreed-only share, interval
    flag-counts.csv   per group: units flagged by each coder, by both and by at least one (exploratory; no reliability claim)
Read-only on the coder files and the private files. Exit code 1 on any integrity problem.
Code license: MIT (tools/LICENSE).
"""
import argparse
import os
import re
import sys

import agreement as A
import shares as S

FLAG_RE = re.compile(r"^\s*(I1|cyber)(?![A-Za-z0-9])")
VARIANTS = ("as-coded", "I1-recoded", "cyber-separate")
SHOWN = {"I1-recoded": ("HWS", "REL"), "cyber-separate": ("SAF", "SAF-cyber")}


def flag_of(notes):
    m = FLAG_RE.match(notes or "")
    return m.group(1) if m else ""


def relabel(code, flag, variant):
    if variant == "I1-recoded" and code == "HWS" and flag == "I1":
        return "REL"
    if variant == "cyber-separate" and code == "SAF" and flag == "cyber":
        return "SAF-cyber"
    return code


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--outputs", default=os.path.join(A.ROOT, "analysis", "coding", "outputs"))
    ap.add_argument("--units", required=True, help="units_BLIND.csv")
    ap.add_argument("--key", required=True, help="the private key")
    ap.add_argument("--out", default=os.path.join(A.ROOT, "_private", "analysis"))
    a = ap.parse_args(argv)
    problems = []
    coder = {c: A.load_coder(a.outputs, c, problems) for c in A.CODERS}
    groups = A.load_groups(a.units, a.key, problems)
    for c in A.CODERS:
        if groups and set(coder[c]) != set(groups):
            problems.append("%s: %d units missing, %d unexpected" % (c, len(set(groups) - set(coder[c])), len(set(coder[c]) - set(groups))))
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1

    units = [k for k in sorted(groups) if k[1] in A.KAPPA_QUESTIONS]
    rows, flag_rows, console = [], [], []
    for group in ("models", "HSE"):
        ks = [k for k in units if groups[k] == group]
        if not ks:
            continue
        for variant in VARIANTS:
            pairs = []
            for k in ks:
                labels = []
                for c in A.CODERS:
                    r = coder[c][k]
                    labels.append(relabel(r["primary_code"].strip(), flag_of(r["notes"]), variant))
                pairs.append(tuple(labels))
            for r in S.share_rows(group, "variant", variant, pairs):
                rows.append(r)
                if variant in SHOWN and r[3] in SHOWN[variant]:
                    console.append("%-6s %-14s %-9s claude %5.1f%%  mistral %5.1f%%  [%5.1f .. %5.1f]%%  (units %d)" %
                                   (group, variant, r[3], 100 * float(r[9]), 100 * float(r[10]),
                                    100 * float(r[12]), 100 * float(r[13]), r[4]))
        for flag, code in (("I1", "HWS"), ("cyber", "SAF")):
            fl = {c: {k for k in ks if coder[c][k]["primary_code"].strip() == code and flag_of(coder[c][k]["notes"]) == flag}
                  for c in A.CODERS}
            flag_rows.append([group, flag, code, len(ks), len(fl["claude"]), len(fl["mistral"]),
                              len(fl["claude"] & fl["mistral"]), len(fl["claude"] | fl["mistral"])])
    A.write_csv(os.path.join(a.out, "sensitivity.csv"),
                ["group", "dimension", "variant", "code", "units", "claude_n", "mistral_n", "both_n", "either_n",
                 "claude_share", "mistral_share", "agreed_only_share", "interval_low", "interval_high"], rows)
    A.write_csv(os.path.join(a.out, "flag-counts.csv"),
                ["group", "flag", "on_code", "units", "claude_n", "mistral_n", "both_n", "either_n"], flag_rows)

    print("Sensitivity analyses (share of each coder; [interval: both coders .. at least one coder])")
    print("\n".join(console))
    print("Flags (units: claude / mistral / both / at least one)")
    for g, flag, code, n, c1, c2, b, e in flag_rows:
        print("%-6s %-5s on %s: of %d units  %d / %d / %d / %d" % (g, flag, code, n, c1, c2, b, e))
    print("Written to %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

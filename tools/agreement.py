#!/usr/bin/env python3
"""Agreement of the two AI coders on the primary code, and the category shares as intervals (decision D6).

Usage (from the repository root):
    python tools/agreement.py --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv

Reads the coders' accepted files analysis/coding/outputs/{claude,mistral}_batch-NN.csv (not the _rejected and _unquoted files), matches units on
(session_id, question, unit_no) (rank_if_any is not used), and splits them into the model units and the
external HSE units with the key (the same row-by-row check as idv_lenient_count.py).
Writes to --out (default _private/analysis/):
    merged-codes.csv          one row per unit: group, question, unit_no, both coders' primary code
    agreement.csv             units, agreements, observed agreement, expected agreement and Cohen's kappa per group and question
    confusion.csv             the non-empty cells of the confusion table per group and question
    category-intervals.csv    per group, question and code: each coder's share, the agreed-only share and the interval
                              (lower end: both coders gave the code; upper end: at least one gave it; both as a share of all units of the cell;
                              agreed_only_share is the share among the units on which both agree)
    q6-ratings.csv            the Q6 rating of each coder, read as a number (not part of the kappa)
Read-only on the coder files and the private files. Exit code 1 on any integrity problem.
Code license: MIT (tools/LICENSE).
"""
import argparse
import collections
import csv
import glob
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODERS = ("claude", "mistral")
KAPPA_QUESTIONS = ("Q2", "Q4", "Q5")
HSE_RE = re.compile(r"^HSE-\d{3}$")
COLS = ["session_id", "question", "unit_no", "rank_if_any", "text_short", "primary_code",
        "model_vs_system_tag", "stance_if_Q4", "notes"]


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(io.StringIO(f.read())))


def load_coder(directory, coder, problems):
    """One dict per coder: (blind id, question, unit_no) -> row. Duplicates and missing files are problems."""
    # only the accepted file of each batch: not the *_rejected-N.csv and *_unquoted.csv files kept beside it
    files = sorted(p for p in glob.glob(os.path.join(directory, "%s_batch-*.csv" % coder))
                   if re.fullmatch(r"%s_batch-\d{2}\.csv" % coder, os.path.basename(p)))
    if not files:
        problems.append("no %s_batch-*.csv in %s" % (coder, directory))
    rows = {}
    for path in files:
        for r in read_csv(path):
            k = (r["session_id"].strip(), r["question"].strip(), r["unit_no"].strip())
            if k in rows:
                problems.append("%s: unit %s appears twice (%s)" % (coder, "/".join(k), os.path.basename(path)))
            rows[k] = r
    return rows


def load_groups(units_path, key_path, problems):
    """Blind unit -> 'HSE' or 'models', from the key (which must match units_BLIND.csv row by row)."""
    blind = read_csv(units_path)
    key = read_csv(key_path)
    if len(blind) != len(key) or any((b["answer_id"], b["unit_no"]) != (k["answer_id"], k["unit_no"])
                                     for b, k in zip(blind, key)):
        problems.append("the key does not match units_BLIND.csv row by row")
        return {}
    groups = {}
    for b, k in zip(blind, key):
        groups[(b["answer_id"], b["question"], b["unit_no"])] = "HSE" if HSE_RE.match(k["session_id"]) else "models"
    return groups


def rating(text):
    m = re.search(r"\d+(?:\.\d+)?", text or "")
    return float(m.group()) if m else None


def kappa(pairs):
    """(n, agreements, po, pe, kappa) for a list of (code_a, code_b); kappa is None where it is undefined."""
    n = len(pairs)
    if n == 0:
        return 0, 0, None, None, None
    agree = sum(1 for a, b in pairs if a == b)
    ca = collections.Counter(a for a, _ in pairs)
    cb = collections.Counter(b for _, b in pairs)
    po = agree / n
    pe = sum(ca[c] * cb[c] for c in set(ca) | set(cb)) / (n * n)
    k = None if pe == 1 else (po - pe) / (1 - pe)
    return n, agree, po, pe, k


def fmt(x, nd=3):
    return "" if x is None else ("%.*f" % (nd, x))


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--outputs", default=os.path.join(ROOT, "analysis", "coding", "outputs"))
    ap.add_argument("--units", required=True, help="units_BLIND.csv")
    ap.add_argument("--key", required=True, help="the private key (same rows as units_BLIND.csv)")
    ap.add_argument("--out", default=os.path.join(ROOT, "_private", "analysis"))
    a = ap.parse_args(argv)
    problems = []

    coder = {c: load_coder(a.outputs, c, problems) for c in CODERS}
    groups = load_groups(a.units, a.key, problems)
    units = set(groups)
    for c in CODERS:
        keys = set(coder[c])
        if groups and keys != units:
            problems.append("%s: %d units missing, %d unexpected" % (c, len(units - keys), len(keys - units)))
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1

    order = sorted(units, key=lambda k: (k[1], k[0], int(k[2]) if k[2].isdigit() else 0))
    merged = [[groups[k], k[1], k[2], k[0], coder["claude"][k]["primary_code"].strip(),
               coder["mistral"][k]["primary_code"].strip()] for k in order if k[1] in KAPPA_QUESTIONS]
    write_csv(os.path.join(a.out, "merged-codes.csv"),
              ["group", "question", "unit_no", "blind_id", "claude", "mistral"], merged)

    cells = collections.defaultdict(list)           # (group, question) -> [(claude, mistral)]
    for g, q, _, _, x, y in merged:
        cells[(g, q)].append((x, y))
        cells[(g, "all")].append((x, y))
    lines, agr_rows, conf_rows, int_rows = [], [], [], []
    for g in ("models", "HSE"):
        for q in list(KAPPA_QUESTIONS) + ["all"]:
            pairs = cells.get((g, q), [])
            if not pairs:
                continue
            n, agree, po, pe, kap = kappa(pairs)
            agr_rows.append([g, q, n, agree, n - agree, fmt(po), fmt(pe), fmt(kap)])
            for (x, y), cnt in sorted(collections.Counter(pairs).items()):
                conf_rows.append([g, q, x, y, cnt])
            ca = collections.Counter(x for x, _ in pairs)
            cb = collections.Counter(y for _, y in pairs)
            both = collections.Counter(x for x, y in pairs if x == y)
            either = collections.Counter()
            for x, y in pairs:
                either[x] += 1
                if y != x:
                    either[y] += 1
            for code in sorted(set(ca) | set(cb)):
                int_rows.append([g, q, code, n, ca[code], cb[code], both[code], either[code],
                                 fmt(ca[code] / n), fmt(cb[code] / n), fmt(both[code] / agree if agree else None),
                                 fmt(both[code] / n), fmt(either[code] / n)])
            lines.append("%-6s %-4s units %3d  agree %3d  disagree %3d  po %s  kappa %s" %
                         (g, q, n, agree, n - agree, fmt(po), fmt(kap) or "undefined"))
    write_csv(os.path.join(a.out, "agreement.csv"),
              ["group", "question", "units", "agreements", "disagreements", "observed", "expected", "kappa"], agr_rows)
    write_csv(os.path.join(a.out, "confusion.csv"), ["group", "question", "claude", "mistral", "units"], conf_rows)
    write_csv(os.path.join(a.out, "category-intervals.csv"),
              ["group", "question", "code", "units", "claude_n", "mistral_n", "both_n", "either_n",
               "claude_share", "mistral_share", "agreed_only_share", "interval_low", "interval_high"], int_rows)

    q6 = [[k[0], k[2], coder["claude"][k]["primary_code"].strip(), coder["mistral"][k]["primary_code"].strip(),
           fmt(rating(coder["claude"][k]["primary_code"]), 1), fmt(rating(coder["mistral"][k]["primary_code"]), 1)]
          for k in order if k[1] == "Q6"]
    write_csv(os.path.join(a.out, "q6-ratings.csv"),
              ["blind_id", "unit_no", "claude_text", "mistral_text", "claude_rating", "mistral_rating"], q6)
    unread = sum(1 for r in q6 if r[4] == "" or r[5] == "")
    differ = sum(1 for r in q6 if r[4] != "" and r[5] != "" and r[4] != r[5])

    print("Agreement of the two coders on the primary code (Cohen's kappa; Q6 is a rating, not a category)")
    print("\n".join(lines))
    print("Q6 ratings: %d answers, %d differ as numbers, %d not readable as a number" % (len(q6), differ, unread))
    print("Written to %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

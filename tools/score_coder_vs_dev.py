#!/usr/bin/env python3
"""Compare a coder's CSV with the author's development coding and the validation set.

Usage:
    python tools/score_coder_vs_dev.py coder-output.csv dev-coding-pilot.csv idv-validation-set.csv key.csv

The author's development coding is NOT ground truth, and the pilot units shaped
the codebook; these numbers describe the clarity of the codebook, not reliability.
Themes in Q6 notes may be separated by '|' or ';'.
Code license: MIT (tools/LICENSE).
"""
import collections
import csv
import re
import sys


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb.get(k, 0) for k in ca) / n / n
    return po, ((po - pe) / (1 - pe) if pe < 1 else 1.0)


def themes(note):
    m = re.findall(r"themes=([A-Z|;]+)", note)
    return {x for x in re.split(r"[|;]", m[0]) if x} if m else set()


def reason(note):
    m = re.search(r"reason=([\w-]+)", note)
    return m.group(1) if m else "MISSING"


def main(coder_p, dev_p, val_p, key_p):
    coder = list(csv.DictReader(open(coder_p, encoding="utf-8-sig")))
    dev = list(csv.DictReader(open(dev_p, encoding="utf-8-sig")))
    val = {r["item_id"]: r for r in csv.DictReader(open(val_p, encoding="utf-8-sig"))}
    key = {r["answer_id"]: r["session_id"] for r in csv.DictReader(open(key_p, encoding="utf-8"))}
    D = {(r["session_id"], r["question"], r["unit_no"]): r for r in dev}
    pairs, vpairs = [], []
    for r in coder:
        s = key[r["session_id"]]
        if s in val:
            vpairs.append((s, val[s], r))
            continue
        d = D.get((s, r["question"], r["unit_no"]))
        if d:
            pairs.append((r["question"], s, r["unit_no"], d["primary_code"], r["primary_code"], d, r))
    cat = [p for p in pairs if p[0] in ("Q2", "Q4", "Q5")]
    print("== Pilot units vs author development coding (not ground truth) ==")
    groups = [("ALL", cat)] + [(q, [p for p in cat if p[0] == q]) for q in ("Q2", "Q4", "Q5")]
    for label, sub in groups:
        if sub:
            po, k = kappa([p[3] for p in sub], [p[4] for p in sub])
            print("%s: n=%d agreement=%.3f kappa=%.3f" % (label, len(sub), po, k))
    print("UNC/NONE from coder:", sum(p[4] in ("UNC", "NONE") for p in cat))
    print("\nDisagreements (author -> coder):")
    c = collections.Counter()
    for q, s, u, a, b, d, r in cat:
        if a != b:
            c[(a, b)] += 1
            print("  %s %s u%s: %s -> %s | %s" % (s, q, u, a, b, d["text_short"][:60]))
    print("Confusions:", c.most_common(8))
    q4 = [p for p in pairs if p[0] == "Q4"]
    if q4:
        t = [(p[5]["model_vs_system_tag"], p[6]["model_vs_system_tag"]) for p in q4]
        print("\nQ4 M/S tag agreement: %d/%d" % (sum(x == y for x, y in t), len(t)))
        st = collections.defaultdict(set)
        for p in q4:
            st[p[1]].add((p[5]["stance_if_Q4"], p[6]["stance_if_Q4"]))
        ok = sum(1 for v in st.values() if len({a for a, b in v}) == 1 and all(a == b for a, b in v))
        print("Q4 stance agreement (answers): %d/%d" % (ok, len(st)))
    q5 = [p for p in pairs if p[0] == "Q5"]
    if q5:
        ok = sum(reason(p[5]["notes"]) == reason(p[6]["notes"]) for p in q5)
        print("Q5 reason agreement: %d/%d (MISSING = coder gave no reason=)" % (ok, len(q5)))
    q6 = [p for p in pairs if p[0] == "Q6"]
    if q6:
        num = lambda s: re.findall(r"\d(?:\.\d)?", s)
        print("Q6 rating agreement: %d/%d" % (sum(num(p[3]) == num(p[4]) for p in q6), len(q6)))
        j = [len(themes(p[5]["notes"]) & themes(p[6]["notes"])) / max(1, len(themes(p[5]["notes"]) | themes(p[6]["notes"]))) for p in q6]
        print("Q6 theme overlap (mean Jaccard): %.3f" % (sum(j) / len(j)))
    print("\n== IDV validation set (expected codes written independently) ==")
    if vpairs:
        ok = sum(r["primary_code"] == v["expected_code"] for s, v, r in vpairs)
        tp = sum(r["primary_code"] == "IDV" and v["expected_code"] == "IDV" for s, v, r in vpairs)
        fn = sum(r["primary_code"] != "IDV" and v["expected_code"] == "IDV" for s, v, r in vpairs)
        fp = sum(r["primary_code"] == "IDV" and v["expected_code"] != "IDV" for s, v, r in vpairs)
        print("exact match: %d/%d" % (ok, len(vpairs)))
        print("IDV recall %d/%d, IDV false positives %d" % (tp, tp + fn, fp))
        for s, v, r in sorted(vpairs):
            if r["primary_code"] != v["expected_code"]:
                print("  %s: expected %s got %s | %s" % (s, v["expected_code"], r["primary_code"], v["text"][:70]))


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])

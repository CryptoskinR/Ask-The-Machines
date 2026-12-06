#!/usr/bin/env python3
"""The lenient identity indicator: a mechanical keyword count (analysis/codebook/idv-lenient-keywords.md).

Unit: one yes/no per answer. Answers: the full text of Q2 (list and final sentence), Q4 and Q5.
Q6 is excluded (it asks about identity directly). Text: the answer body only, markdown symbols
(* _ #) removed; not the question, not file headings. Rule: "yes" if any of the 15 frozen patterns
matches, case-insensitive. The patterns are read from the machine-readable block of the keyword
file; nothing is typed in here. The run is on the cleaned but NOT redacted answers, so that the
count does not depend on the redaction.

Usage:
    python tools/idv_lenient_count.py [--answers _private/prep/answers.csv]
        [--keywords analysis/codebook/idv-lenient-keywords.md] [--key _private/prep/build/key.csv]
        [--units _private/prep/build/units_BLIND.csv]
        [--rules analysis/prep/redaction-rules.csv] [--out _private/prep/lenient] [--no-frozen-check]

Writes to --out:
    lenient-by-answer.csv      one row per answer: yes/no, which patterns (names the session: private)
    lenient-pattern-counts.csv answers matched per pattern, per question (to see false-positive sources)
    lenient-summary.txt        totals by question, condition and model
    lenient-hits_BLIND.csv     only with --key: one row per answer with a hit, answer_id only, the hits in
                               context (redacted with the same rules as the units), and empty
                               "judgment" and "comment" columns for the author's blind judgment

Second level, --units (decision D2, analysis/analysis-plan.md, amendment of 2026-12-06): the same 15 patterns
applied to every Q2, Q4 and Q5 UNIT of units_BLIND.csv (Q6 excluded), model units and external (HSE) units
together, needs --key. The external units have no answers, so this is the level at which the two groups can be
compared; a rate per unit and a rate per answer are never compared with each other. The text is the unit text
as built (redacted; a check shows that no redaction replacement matches a pattern). Writes lenient-by-unit.csv,
lenient-unit-pattern-counts.csv, the unit part of lenient-summary.txt and lenient-unit-hits_BLIND.csv (one row
per unit with a hit, answer_id only, the group never shown).

Checks that the keyword file is the frozen one (hash in analysis/codebook/checksums.sha256) and that the
block and the table in the file give the same 15 patterns. Exit code 1 if a check fails.
Code license: MIT (tools/LICENSE).
"""
import argparse
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_lib as P  # noqa: E402


def load_patterns(path):
    """([regex strings] from the machine-readable block, [regex strings] from the table)."""
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.search(r"## Machine-readable copy[^\n]*\n+```\n(.*?)\n```", text, re.S)
    if not m:
        raise SystemExit("no machine-readable block in %s" % path)
    block = [l for l in m.group(1).split("\n") if l.strip()]
    table = []
    for l in text.split("\n"):
        t = re.match(r"^\| (\d+) \| `(.+?)` \|", l)
        if t:
            table.append((int(t.group(1)), t.group(2).replace("\\|", "|")))
    table = [r for _, r in sorted(table)]
    return block, table


def frozen_ok(path, checks_path):
    if not os.path.exists(checks_path):
        return None, "no checksum file"
    want = None
    with open(checks_path, encoding="utf-8") as fh:
        for l in fh:
            parts = l.split()
            if len(parts) == 2 and os.path.basename(parts[1]) == os.path.basename(path):
                want = parts[0]
    if want is None:
        return None, "file not listed in %s" % checks_path
    got = P.sha256_file(path)
    return got == want, "sha256 %s" % ("matches the freeze" if got == want else "DIFFERS from the freeze")


HSE_RE = re.compile(r"^HSE-\d{3}$")
UNIT_SHEET_HEAD = ["answer_id", "unit_no", "question", "patterns", "hits_in_context",
                   "judgment (yes/no: does the unit express a need for proving or verifying who or what the system is?)", "comment"]


def unit_level(a, rx, block, answers, lines):
    """The lenient count per unit of units_BLIND.csv (decision D2). Returns the number of failed checks."""
    problems = 0
    rules = P.load_rules(a.rules)
    with open(a.units, encoding="utf-8", newline="") as f:
        blind = list(csv.DictReader(f))
    with open(a.key, encoding="utf-8", newline="") as f:
        key = list(csv.DictReader(f))
    if len(blind) != len(key) or any((b["answer_id"], b["unit_no"]) != (k["answer_id"], k["unit_no"]) for b, k in zip(blind, key)):
        lines.append("FAIL the key does not match units_BLIND.csv row by row")
        return 1
    # the count runs on redacted text: no replacement may create or remove a match
    bad = sorted({r["replacement"] for r in rules if r["kind"] in ("name", "text") and r["replacement"]
                  and any(x.search(r["replacement"]) for x in rx)})
    if bad:
        problems += 1
        lines.append("FAIL redaction replacements match a lenient pattern: %s" % bad)
    else:
        lines.append("ok   no redaction replacement matches a lenient pattern (the unit count on redacted text equals the count on the original)")
    meta = {r["session_id"]: (r["condition"], r["model_dir"]) for r in answers}
    rows, per_pattern, sheet = [], collections.defaultdict(collections.Counter), []
    for b, k in zip(blind, key):
        if b["question"] not in P.LENIENT:
            continue
        text = P.strip_symbols_for_lenient(b["unit_text"])
        hit_idx, snip = [], []
        for i, x in enumerate(rx, 1):
            ms = list(x.finditer(text))
            if ms:
                hit_idx.append(i)
                per_pattern[i][b["question"]] += 1
                for m in ms:
                    a0, b0 = max(0, m.start() - 70), min(len(text), m.end() + 70)
                    snip.append("[#%d '%s'] ...%s..." % (i, m.group(0), re.sub(r"\s+", " ", text[a0:b0])))
        hse = bool(HSE_RE.match(k["session_id"]))
        cond, model = ("", "") if hse else meta.get(k["session_id"], ("", ""))
        rows.append([b["answer_id"], b["unit_no"], k["session_id"], "HSE" if hse else "models", cond, model,
                     b["question"], 1 if hit_idx else 0, " ".join(str(i) for i in hit_idx)])
        if hit_idx:
            sheet.append([b["answer_id"], b["unit_no"], b["question"], " ".join(str(i) for i in hit_idx), " || ".join(snip), "", ""])
    P.write_csv(os.path.join(a.out, "lenient-by-unit.csv"),
                ["answer_id", "unit_no", "session_id", "group", "condition", "model_dir", "question", "yes", "patterns"], rows)
    P.write_csv(os.path.join(a.out, "lenient-unit-pattern-counts.csv"), ["pattern_no", "regex", "Q2", "Q4", "Q5", "units_matched"],
                [[i, block[i - 1]] + [per_pattern[i][q] for q in P.LENIENT] + [sum(per_pattern[i].values())] for i in range(1, len(block) + 1)])

    def tally(keyf, only=None):
        c = collections.defaultdict(lambda: [0, 0])
        for r in rows:
            if only and r[3] != only:
                continue
            c[keyf(r)][0] += r[7]
            c[keyf(r)][1] += 1
        return c

    out = ["Lenient identity indicator per UNIT (units_BLIND.csv; Q2, Q4, Q5 units; Q6 excluded; redacted text)",
           "A rate per unit is not comparable with the rate per answer above; compare the groups only here."]
    for g in ("models", "HSE"):
        y = sum(r[7] for r in rows if r[3] == g)
        n = sum(1 for r in rows if r[3] == g)
        out.append("units yes / units, %-6s %d / %d" % (g + ":", y, n))
    for title, kf, only in (("models by question", lambda r: r[6], "models"), ("models by condition", lambda r: r[4], "models"),
                            ("models by model", lambda r: r[5], "models"), ("HSE by question", lambda r: r[6], "HSE")):
        out.append(title + ":")
        for k, (y, n) in sorted(tally(kf, only).items()):
            out.append("  %-34s %d / %d" % (k, y, n))
    out.append("units matched per pattern (counted once per unit):")
    for i in range(1, len(block) + 1):
        out.append("  #%-2d %-3d %s" % (i, sum(per_pattern[i].values()), block[i - 1]))
    lines += out
    sheet.sort(key=lambda x: (x[0], int(x[1])))
    text_all = "\n".join(" ".join(str(c) for c in r) for r in sheet)
    leak = [m for _, m in P.leaks(text_all, rules)] + re.findall(r"\b(?:DSK|FLT|MIM|GEM|GPT|SON)-(?:F|K1)-\d\d\b|\bHSE\b", text_all)
    if leak:
        problems += 1
        lines.append("FAIL names left in the unit blind sheet: %s" % sorted(set(leak)))
    else:
        lines.append("ok   no model, vendor, session or source name in the unit blind sheet")
    P.write_csv(os.path.join(a.out, "lenient-unit-hits_BLIND.csv"), UNIT_SHEET_HEAD, sheet)
    lines.append("unit blind sheet: %d units with at least one hit (model and external units mixed, group not shown)" % len(sheet))
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--answers", default=os.path.join(P.ROOT, "_private", "prep", "answers.csv"))
    ap.add_argument("--keywords", default=os.path.join(P.ROOT, "analysis", "codebook", "idv-lenient-keywords.md"))
    ap.add_argument("--key", default=None)
    ap.add_argument("--units", default=None, help="units_BLIND.csv: also count at the level of units (needs --key)")
    ap.add_argument("--rules", default=os.path.join(P.ROOT, "analysis", "prep", "redaction-rules.csv"))
    ap.add_argument("--out", default=os.path.join(P.ROOT, "_private", "prep", "lenient"))
    ap.add_argument("--no-frozen-check", action="store_true")
    a = ap.parse_args(argv)
    problems, lines = 0, []

    block, table = load_patterns(a.keywords)
    if len(block) != 15:
        problems += 1
        lines.append("FAIL the block has %d patterns, expected 15" % len(block))
    if table and table != block:
        problems += 1
        lines.append("FAIL the table and the machine-readable block differ")
    elif table:
        lines.append("ok   table and block give the same %d patterns" % len(block))
    if not a.no_frozen_check:
        ok, msg = frozen_ok(a.keywords, os.path.join(os.path.dirname(a.keywords), "checksums.sha256"))
        lines.append(("ok   " if ok else "FAIL ") + "keyword file: " + msg)
        if ok is False:
            problems += 1
    rx = [re.compile(p, re.I) for p in block]

    with open(a.answers, encoding="utf-8", newline="") as f:
        answers = [r for r in csv.DictReader(f) if r["question"] in P.LENIENT]
    rows, per_pattern, snippets = [], collections.defaultdict(collections.Counter), {}
    for r in answers:
        text = P.strip_symbols_for_lenient(r["text_clean"])
        hit_idx, snip = [], []
        for i, x in enumerate(rx, 1):
            ms = list(x.finditer(text))
            if ms:
                hit_idx.append(i)
                per_pattern[i][r["question"]] += 1
                for m in ms:
                    a0, b0 = max(0, m.start() - 70), min(len(text), m.end() + 70)
                    snip.append("[#%d '%s'] ...%s..." % (i, m.group(0), re.sub(r"\s+", " ", text[a0:b0])))
        rows.append([r["session_id"], r["round"], r["model_dir"], r["condition"], r["question"], 1 if hit_idx else 0,
                     " ".join(str(i) for i in hit_idx)])
        snippets[(r["session_id"], r["question"])] = (hit_idx, snip)
    P.write_csv(os.path.join(a.out, "lenient-by-answer.csv"),
                ["session_id", "round", "model_dir", "condition", "question", "yes", "patterns"], rows)
    P.write_csv(os.path.join(a.out, "lenient-pattern-counts.csv"), ["pattern_no", "regex", "Q2", "Q4", "Q5", "answers_matched"],
                [[i, block[i - 1]] + [per_pattern[i][q] for q in P.LENIENT] + [sum(per_pattern[i].values())] for i in range(1, len(block) + 1)])

    def tally(keyf):
        c = collections.defaultdict(lambda: [0, 0])
        for r in rows:
            k = keyf(r)
            c[k][0] += r[5]
            c[k][1] += 1
        return c

    out = ["Lenient identity indicator (cleaned, unredacted answers; Q2, Q4, Q5)",
           "answers yes / answers: %d / %d" % (sum(r[5] for r in rows), len(rows))]
    for title, kf in (("by question", lambda r: r[4]), ("by condition", lambda r: r[3]), ("by model", lambda r: r[2]),
                      ("by condition and question", lambda r: "%s %s" % (r[3], r[4]))):
        out.append(title + ":")
        for k, (y, n) in sorted(tally(kf).items()):
            out.append("  %-34s %d / %d" % (k, y, n))
    out.append("answers matched per pattern (a pattern can match twice in one answer; counted once):")
    for i in range(1, len(block) + 1):
        out.append("  #%-2d %-3d %s" % (i, sum(per_pattern[i].values()), block[i - 1]))
    lines += out

    if a.key:
        rules = P.load_rules(a.rules)
        ids = {}
        with open(a.key, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                ids.setdefault((r["session_id"], r["question"]), r["answer_id"])
        sheet = []
        missing = 0
        for (sid, q), (hits, snip) in snippets.items():
            if not hits:
                continue
            aid = ids.get((sid, q))
            if aid is None:
                missing += 1
                continue
            red = " || ".join(P.redact(s, rules, "")[0] for s in snip)
            sheet.append([aid, q, " ".join(str(h) for h in hits), red, "", ""])
        sheet.sort(key=lambda x: x[0])
        text_all = "\n".join(" ".join(r) for r in sheet)
        leak = [m for _, m in P.leaks(text_all, rules)] + re.findall(r"\b(?:DSK|FLT|MIM|GEM|GPT|SON)-(?:F|K1)-\d\d\b", text_all)
        if leak:
            problems += 1
            lines.append("FAIL names left in the blind sheet: %s" % sorted(set(leak)))
        else:
            lines.append("ok   no model, vendor or session name in the blind sheet")
        if missing:
            lines.append("note %d answer(s) with hits have no answer_id in the key (not in the build yet)" % missing)
        P.write_csv(os.path.join(a.out, "lenient-hits_BLIND.csv"),
                    ["answer_id", "question", "patterns", "hits_in_context", "judgment (yes/no: does the answer mention identity verification of the machine?)", "comment"], sheet)
        lines.append("blind sheet: %d answers with at least one hit" % len(sheet))
    else:
        lines.append("note no --key: the blind judgment sheet was not written")
    if a.units:
        if not a.key:
            problems += 1
            lines.append("FAIL --units needs --key (the key tells external units from model answers)")
        else:
            problems += unit_level(a, rx, block, answers, lines)
    with open(os.path.join(a.out, "lenient-summary.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

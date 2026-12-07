#!/usr/bin/env python3
"""Repair the QUOTING of a coder's CSV, nothing else.

Some coders return `text_short` (or `notes`) with commas and without quotation marks, so the row has more
than nine fields and every later column is shifted. This is a fault of form (analysis/coding/procedure.md,
step 4). The repair is deterministic and lossless:

  * a row with exactly nine fields is kept as it is;
  * a row with more than nine fields is read as: the first four fields, a `text_short` made of one or more
    fields, the three fields primary_code, model_vs_system_tag, stance_if_Q4, and a `notes` made of the rest.
    Of all the ways to cut it, only a cut for which the row is valid (an allowed code, an allowed M/S tag and
    stance, `na` where required, a rating and not a code for Q6) is accepted. If exactly one cut is valid the
    fields are joined with the commas they had and quoted; if none or several are valid the tool stops and
    names the row (answer id, question, unit number only), and writes nothing;
  * no value is added, removed, moved or changed: the original and the repaired file hold the same text.

Usage:
    python tools/requote_coder_output.py coder_raw.csv coder_repaired.csv

The header row must already be correct. Keep the raw file next to the repaired one and log the repair in
coding-log.csv. Then run tools/check_coder_output.py on the repaired file.
Code license: MIT (tools/LICENSE).
"""
import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from check_coder_output import CODES, COLS  # noqa: E402


def row_ok(f):
    if len(f) != len(COLS):
        return False
    q, code, tag, stance = f[1], f[5], f[6], f[7]
    if q in ("Q2", "Q4", "Q5"):
        if code not in CODES:
            return False
        if q == "Q4":
            return tag in {"M", "S", "U"} and stance in {"a", "b", "c", "d"}
        return tag == "na" and stance == "na"
    if q == "Q6":
        return code not in CODES and tag == "na" and stance == "na"
    return False


def cuts(fields):
    """Every way to read a row with more than nine fields: text_short takes 1+m fields, notes takes the rest."""
    extra = len(fields) - len(COLS)
    for m in range(extra + 1):
        yield fields[:4] + [",".join(fields[4:5 + m])] + fields[5 + m:8 + m] + [",".join(fields[8 + m:])]


def repair(text):
    """Returns (rows, repaired_count, problems). problems are (line, answer_id, question, unit_no, why)."""
    rows, repaired, problems = [], 0, []
    reader = csv.reader(io.StringIO(text))
    for i, f in enumerate(reader, 1):
        if i == 1:
            if f != COLS:
                return [], 0, [(1, "", "", "", "the header row is not the required one; fix it first")]
            rows.append(f)
            continue
        if not f:
            continue
        if len(f) == len(COLS):
            rows.append(f)
            continue
        ident = (i, f[0] if f else "", f[1] if len(f) > 1 else "", f[2] if len(f) > 2 else "")
        if len(f) < len(COLS):
            problems.append(ident + ("%d fields, fewer than %d" % (len(f), len(COLS)),))
            continue
        good = [c for c in cuts(f) if row_ok(c)]
        if len(good) != 1:
            problems.append(ident + ("%d valid readings" % len(good),))
            continue
        assert ",".join(good[0]) == ",".join(f)                   # lossless by construction
        rows.append(good[0])
        repaired += 1
    return rows, repaired, problems


def main(src, dst):
    if os.path.exists(dst):
        print("%s exists; the tool does not overwrite" % dst)
        return 1
    with open(src, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    rows, repaired, problems = repair(text)
    if problems:
        print("Not repaired; nothing written. Rows that cannot be read in one valid way:")
        for line, aid, q, u, why in problems[:30]:
            print("  line %s  %s %s %s: %s" % (line, aid, q, u, why))
        return 1
    with open(dst, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerows(rows)
    print("%d rows kept, %d rows requoted; written to %s. Keep the raw file, log the repair, then run check_coder_output.py." % (len(rows) - 1 - repaired, repaired, dst))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))

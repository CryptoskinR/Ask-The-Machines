#!/usr/bin/env python3
"""Decision D3 (analysis/unit-preparation.md): split the blind units into coder batches and draw the
author's 20% sample. Standard library only. Code license: MIT (tools/LICENSE).

Commands (all take --units, the units_BLIND.csv made by prep_units.py build):

  batches   cut the file, in its own (shuffled) order, into batches at answer boundaries: all rows of an
            answer stay in one batch. The number of batches is the smallest that keeps every batch at or
            under --max rows (default 70); the cuts are placed at the answer boundaries nearest to equal
            sizes. Writes DIR/batch-NN_BLIND.csv (same header as the units file) and DIR/batches.csv
            (batch, file, first and last answer_id, answers, rows, sha256). Needs no key.
  sample    the author's sample: a seeded random 20% of the ANSWERS (not units: a Q2 list and the Q4 stance
            need the whole answer), drawn separately in five strata (Q2, Q4 of the models, Q5, Q6, external
            units), so that no stratum is missed. Needs --key (it tells the external units from the model
            answers) and is run by the author: the key stays private. --seed auto takes the first 8 hex digits
            of the SHA-256 of the units file as an integer, so that nobody can choose the sample. Writes
            DIR/author-sample_BLIND.csv (whole answers, in the order of the units file) and
            DIR/author-sample-strata.csv (answer_id, stratum: PRIVATE, it names the group).
  check     verify batches (and the sample): every row of the units file exactly once and in order, no answer
            split, sizes, hashes in batches.csv; the sample holds whole answers of the units file only.
  package   one folder per batch (and one for the author's sample) in DIR/packages/, each with the three files
            a coder receives: the batch, the coder edition of the codebook (checked against the frozen hash in
            analysis/codebook/checksums.sha256, line endings normalised to LF) and the coder instructions of
            the main coding; plus DIR/packages/PROMPT.txt, the one fixed message to send with them.
  seal      fix the build before any coding: write analysis/coding/build-seal.txt (SHA-256 of units_BLIND.csv,
            of the PRIVATE key.csv, of batches.csv, counts, UTC time) and copy units_BLIND.csv and batches.csv
            to analysis/coding/ for committing. The key itself is never copied. Refuses to overwrite a seal
            (--force, and log why).

Privacy: DIR is private until coding is finished, as is the key.
"""
import argparse
import collections
import csv
import hashlib
import os
import random
import re
import shutil
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODEBOOK_CODER = "codebook-v1.2_CODER.md"
INSTRUCTIONS_CODER = "coder-instructions_CODER.md"
PROMPT = ("Please code the attached batch of answers. Use only the two attached documents, "
          "codebook-v1.2_CODER.md and coder-instructions_CODER.md, and follow the instructions exactly. "
          "Return only the CSV, in the format the instructions describe.")
HSE_RE = re.compile(r"^HSE-\d{3}$")
BLIND_COLS = ["answer_id", "question", "unit_no", "rank_if_any", "focus", "unit_text", "full_answer_for_Q4_stance"]
STRATA = ["Q2", "Q4", "Q5", "Q6", "external"]       # Q4 here means the Q4 answers of the models
MIN_ROWS = 40                                         # a batch smaller than this is a sign of a bad cut


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_rows(path, header, rows):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def group_answers(rows):
    """[(answer_id, [rows])] in file order. The rows of one answer must be together and in order."""
    out, seen = [], set()
    for r in rows:
        if out and out[-1][0] == r["answer_id"]:
            out[-1][1].append(r)
        else:
            if r["answer_id"] in seen:
                raise ValueError("the rows of %s are not together" % r["answer_id"])
            seen.add(r["answer_id"])
            out.append((r["answer_id"], [r]))
    return out


def plan_batches(sizes, max_rows):
    """Answer index ranges (start, end) of the batches for answers of the given row counts."""
    n = sum(sizes)
    cum, c = [], 0
    for s in sizes:
        c += s
        cum.append(c)
    k = max(1, -(-n // max_rows))
    while True:
        cuts, prev = [], 0
        for i in range(1, k):
            t = i * n / k
            lo, hi = prev + 1, len(sizes) - (k - i)       # leave one answer for each later batch
            if lo > hi:
                break
            j = min(range(lo, hi + 1), key=lambda j: (abs(cum[j - 1] - t), j))
            cuts.append(j)
            prev = j
        edges = [0] + cuts + [len(sizes)]
        spans = list(zip(edges[:-1], edges[1:]))
        rows = [sum(sizes[a:b]) for a, b in spans]
        if all(x <= max_rows for x in rows) or k >= len(sizes):
            return spans
        k += 1


def cmd_batches(a):
    answers = group_answers(read_rows(a.units))
    spans = plan_batches([len(r) for _, r in answers], a.max)
    manifest = []
    for no, (s, e) in enumerate(spans, 1):
        part = answers[s:e]
        name = "batch-%02d_BLIND.csv" % no
        path = os.path.join(a.out, name)
        write_rows(path, BLIND_COLS, [[r[c] for c in BLIND_COLS] for _, rows in part for r in rows])
        manifest.append([no, name, part[0][0], part[-1][0], len(part), sum(len(r) for _, r in part), sha256_file(path)])
    write_rows(os.path.join(a.out, "batches.csv"), ["batch", "file", "first_answer_id", "last_answer_id", "answers", "rows", "sha256"], manifest)
    sizes = [m[5] for m in manifest]
    print("%d batches, rows per batch %s (total %d, %d answers); written to %s" % (len(manifest), sizes, sum(sizes), len(answers), a.out))
    if min(sizes) < MIN_ROWS:
        print("WARNING: a batch has fewer than %d rows" % MIN_ROWS)
        return 1
    return 0


def stratum(question, session_id):
    return "external" if HSE_RE.match(session_id) else question


def cmd_sample(a):
    answers = group_answers(read_rows(a.units))
    key = {}
    for r in read_rows(a.key):
        key.setdefault(r["answer_id"], (r["session_id"], r["question"]))
    missing = [aid for aid, _ in answers if aid not in key]
    if missing:
        print("The key has no entry for %d answer(s), e.g. %s" % (len(missing), missing[0]))
        return 1
    seed = int(sha256_file(a.units)[:8], 16) if a.seed == "auto" else int(a.seed)
    by = collections.defaultdict(list)
    for aid, _ in answers:
        sid, q = key[aid]
        by[stratum(q, sid)].append(aid)
    rng = random.Random(seed)
    chosen, counts = set(), []
    for st in STRATA:
        ids = sorted(by.get(st, []))
        if not ids:
            continue
        m = max(1, int(a.share * len(ids) + 0.5))
        pick = rng.sample(ids, m)
        chosen.update(pick)
        counts.append((st, len(ids), m))
    rows = [r for aid, rs in answers if aid in chosen for r in rs]
    write_rows(os.path.join(a.out, "author-sample_BLIND.csv"), BLIND_COLS, [[r[c] for c in BLIND_COLS] for r in rows])
    write_rows(os.path.join(a.out, "author-sample-strata.csv"), ["answer_id", "stratum"],
               sorted([aid, stratum(key[aid][1], key[aid][0])] for aid in chosen))
    total = sum(len(rs) for _, rs in answers)
    print("seed %d (%s)" % (seed, "from the hash of the units file" if a.seed == "auto" else "given"))
    for st, n, m in counts:
        print("  %-9s %3d answers, %3d drawn" % (st, n, m))
    print("sample: %d answers, %d of %d rows (%.1f%%); written to %s" % (len(chosen), len(rows), total, 100.0 * len(rows) / total, a.out))
    return 0


def cmd_check(a):
    ok = True

    def bad(m):
        nonlocal ok
        ok = False
        print("FAIL " + m)

    src = read_rows(a.units)
    src_ids = [(r["answer_id"], r["unit_no"]) for r in src]
    manifest = read_rows(os.path.join(a.out, "batches.csv"))
    got = []
    for m in manifest:
        path = os.path.join(a.out, m["file"])
        if sha256_file(path) != m["sha256"]:
            bad("%s: sha256 differs from batches.csv" % m["file"])
        rows = read_rows(path)
        if list(rows[0].keys()) != BLIND_COLS:
            bad("%s: header differs" % m["file"])
        if len(rows) != int(m["rows"]) or len(rows) > a.max:
            bad("%s: %d rows (manifest %s, max %d)" % (m["file"], len(rows), m["rows"], a.max))
        got += [(r["answer_id"], r["unit_no"]) for r in rows]
    if got != src_ids:
        bad("the batches do not hold every row of the units file exactly once and in order")
    else:
        print("ok   %d batches hold the %d rows of the units file exactly once, in order" % (len(manifest), len(src)))
    owner = collections.defaultdict(set)
    for m in manifest:
        for r in read_rows(os.path.join(a.out, m["file"])):
            owner[r["answer_id"]].add(m["batch"])
    if any(len(v) > 1 for v in owner.values()):
        bad("an answer is split over several batches")
    else:
        print("ok   no answer is split over batches")
    sp = os.path.join(a.out, "author-sample_BLIND.csv")
    if os.path.exists(sp):
        srows = read_rows(sp)
        whole = {aid: [u for x, u in src_ids if x == aid] for aid in {r["answer_id"] for r in srows}}
        have = collections.defaultdict(list)
        for r in srows:
            have[r["answer_id"]].append(r["unit_no"])
        if any(have[aid] != whole[aid] for aid in whole):
            bad("the sample does not hold whole answers of the units file")
        else:
            print("ok   the sample holds %d whole answers of the units file" % len(whole))
    return 0 if ok else 1


def lf_bytes(path):
    with open(path, "rb") as f:
        return f.read().replace(b"\r\n", b"\n")


def frozen_hash(root, name):
    path = os.path.join(root, "analysis", "codebook", "checksums.sha256")
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 2 and parts[-1].lstrip("*") == name:
                return parts[0]
    return None


def cmd_package(a):
    cb = os.path.join(a.root, "analysis", "codebook", CODEBOOK_CODER)
    ci = os.path.join(a.root, "analysis", "coding", INSTRUCTIONS_CODER)
    for p in (cb, ci):
        if not os.path.exists(p):
            print("missing: %s" % p)
            return 1
    cb_bytes, ci_bytes = lf_bytes(cb), lf_bytes(ci)
    want = frozen_hash(a.root, CODEBOOK_CODER)
    if not want:
        print("no frozen hash for %s in analysis/codebook/checksums.sha256" % CODEBOOK_CODER)
        return 1
    if hashlib.sha256(cb_bytes).hexdigest() != want:
        print("FAIL %s does not match its frozen hash (line endings were normalised before the check)" % CODEBOOK_CODER)
        return 1
    manifest = read_rows(os.path.join(a.out, "batches.csv"))
    items = [(m["file"][:-len("_BLIND.csv")], m["file"]) for m in manifest]
    if os.path.exists(os.path.join(a.out, "author-sample_BLIND.csv")):
        items.append(("author-sample", "author-sample_BLIND.csv"))
    root_out = os.path.join(a.out, "packages")
    for name, fname in items:
        d = os.path.join(root_out, name)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, CODEBOOK_CODER), "wb") as f:
            f.write(cb_bytes)
        with open(os.path.join(d, INSTRUCTIONS_CODER), "wb") as f:
            f.write(ci_bytes)
        shutil.copyfile(os.path.join(a.out, fname), os.path.join(d, fname))
    with open(os.path.join(root_out, "PROMPT.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(PROMPT + "\n")
    print("%d packages written to %s (codebook matches its frozen hash); the message to send is in PROMPT.txt" % (len(items), root_out))
    return 0


def cmd_seal(a):
    if not a.key:
        print("seal needs --key (only its hash is written)")
        return 2
    manifest_path = os.path.join(a.out, "batches.csv")
    if not os.path.exists(manifest_path):
        print("run batches first: %s is missing" % manifest_path)
        return 1
    seal = os.path.join(a.public, "build-seal.txt")
    if os.path.exists(seal) and not a.force:
        print("%s exists: a build is sealed once, before any coding (--force overrides; log why)" % seal)
        return 1
    answers = group_answers(read_rows(a.units))
    rows = sum(len(r) for _, r in answers)
    os.makedirs(a.public, exist_ok=True)
    shutil.copyfile(a.units, os.path.join(a.public, "units_BLIND.csv"))
    shutil.copyfile(manifest_path, os.path.join(a.public, "batches.csv"))
    with open(seal, "w", encoding="utf-8", newline="\n") as f:
        f.write("units_BLIND.csv sha256: %s\n" % sha256_file(a.units))
        f.write("key.csv sha256 (the key itself stays private until all coders have finished): %s\n" % sha256_file(a.key))
        f.write("batches.csv sha256: %s\n" % sha256_file(manifest_path))
        f.write("rows: %d\nanswers: %d\nbatches: %d\n" % (rows, len(answers), len(read_rows(manifest_path))))
        f.write("sealed (UTC): %s\n" % time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()))
    print("sealed: %s; copied units_BLIND.csv and batches.csv to %s. Commit and push these three files before any coding." % (seal, a.public))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("command", choices=["batches", "sample", "check", "package", "seal"])
    ap.add_argument("--units", required=True, help="units_BLIND.csv")
    ap.add_argument("--out", required=True, help="output folder (private until coding is finished)")
    ap.add_argument("--key", default=None, help="key.csv (sample only)")
    ap.add_argument("--max", type=int, default=70, help="largest batch, in rows")
    ap.add_argument("--root", default=ROOT, help="repository root (package)")
    ap.add_argument("--public", default=os.path.join(ROOT, "analysis", "coding"), help="folder for the committed seal files (seal)")
    ap.add_argument("--force", action="store_true", help="seal again (log why)")
    ap.add_argument("--share", type=float, default=0.2)
    ap.add_argument("--seed", default="auto", help="an integer, or auto (hash of the units file)")
    a = ap.parse_args(argv)
    if a.command == "sample" and not a.key:
        print("sample needs --key")
        return 2
    return {"batches": cmd_batches, "sample": cmd_sample, "check": cmd_check, "package": cmd_package, "seal": cmd_seal}[a.command](a)


if __name__ == "__main__":
    sys.exit(main())

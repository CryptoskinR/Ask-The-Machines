#!/usr/bin/env python3
"""Steps 2 to 7 of analysis/unit-preparation.md: turn the cleaned answers into blind units.

Commands (all take --prep DIR, default _private/prep, where prep_answers.py wrote answers.csv):

  template-q4   write a first-draft segmentation of every Q4 answer (one candidate unit per line or
                paragraph) to DIR/q4-segmentation-template.csv. A draft to edit, never a result.
  q4-sample     draw a seeded random share (default 20%) of the Q4 answers for the author's check of
                the segmentation, with the answer and its units side by side (DIR/q4-check-sample.csv).
                --seed auto takes the seed from the SHA-256 of the segmentation file (first 8 hex digits
                as an integer), so that nobody can choose which answers get checked.
  seal-q4       fix the segmentation: write its SHA-256 and the sample seed derived from it to
                analysis/prep/q4-segmentation.sha256 (the file itself stays private). Later builds refuse a
                segmentation that no longer matches the seal (--ignore-seal to override, and log why).
  build         make the units: Q2 items (rank 1 to 5) and final sentence, Q4 units from the
                segmentation file, Q5 and Q6 whole answers; redact; random answer ids and order;
                write units_BLIND.csv, key.csv and the logs to --out (default DIR/build); run all checks.
                --hse [FILE] adds the external units (analysis/external-sources/hse-rr1214-units.csv)
                to the same build: one shuffle, one key, one answer id per unit, question label Q4
                (decision D1, analysis/unit-preparation.md). Only unit_id, text and focus are used;
                section, page, kind, other_locations and note never reach the blind file.
  check         re-run the checks on an existing build.

The Q4 segmentation file (DIR/q4-segmentation.csv) has the columns session_id, unit_no, focus, text
(extra columns are ignored; an optional "occurrence" column picks the n-th occurrence of a repeated text).
`text` must be a verbatim span of the answer as it appears after markup removal; `focus` is empty
or a verbatim part of `text`. A unit starts at its lead-in head phrase (analysis/unit-preparation.md, step 3).

Privacy: DIR (default _private/prep) is git-ignored because it names the models. The key (key.csv),
the shuffle seed and the redaction log stay private until all coders have finished.
Code license: MIT (tools/LICENSE).
"""
import argparse
import collections
import csv
import json
import os
import random
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_lib as P  # noqa: E402

HSE_DEFAULT = os.path.join(P.ROOT, "analysis", "external-sources", "hse-rr1214-units.csv")
HSE_ID_RE = re.compile(r"^HSE-\d{3}$")
BLIND_COLS = ["answer_id", "question", "unit_no", "rank_if_any", "focus", "unit_text", "full_answer_for_Q4_stance"]
KEY_COLS = ["answer_id", "session_id", "question", "unit_no"]
EXPECTED = {"Q2": 6, "Q5": 1, "Q6": 1}      # units per answer; Q4 varies
N_SESSIONS = 24
HSE_TOKENS = r"\bHSE\b|Health and Safety Executive|\bUKCA\b|\bPUWER\b|\bRR ?1214\b|\bUK\b|\bU\.K\.|United Kingdom|Great Britain"
NAME_TOKENS = r"deepseek|flint|mimo|gemini|chatgpt|claude|sonnet|openai|anthropic|opencode|xiaomi|\b(?:DSK|FLT|MIM|GEM|GPT|SON)-(?:F|K1)-\d\d\b"


def ws(s):
    return re.sub(r"\s+", " ", s).strip()


def read_answers(prep):
    with open(os.path.join(prep, "answers.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_segmentation(path):
    seg = collections.defaultdict(list)
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            seg[r["session_id"].strip()].append(r)
    return seg


def read_hse(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- Q4

def q4_candidates(clean):
    """Draft: one candidate per line (bullets and numbered lines) or paragraph."""
    text = P.strip_markup(clean)
    out = []
    for para in re.split(r"\n\s*\n", text):
        lines = [l.strip() for l in para.split("\n") if l.strip()]
        out.extend(lines)
    return out


def segment_q4(answer_text, rows, sid):
    """Validate the segmentation rows of one Q4 answer. Returns (units, problems);
    units are (unit_no, focus, text) in order of appearance in the answer.

    A span may be used by more than one unit only when one sentence or passage is split into
    units (rule 1d): then every use has its own non-empty focus, and the uses follow each other."""
    problems, units, groups = [], [], []
    flat = ws(answer_text)
    last_end, last_span = -1, None
    for i, r in enumerate(sorted(rows, key=lambda x: int(x["unit_no"])), 1):
        if int(r["unit_no"]) != i:
            problems.append("%s Q4: unit_no %s out of sequence (expected %d)" % (sid, r["unit_no"], i))
        t = ws(r["text"])
        if not t:
            problems.append("%s Q4 unit %d: empty text" % (sid, i))
            continue
        occ = int((r.get("occurrence") or "1").strip() or 1)
        pos, k = -1, 0
        while k < occ:
            pos = flat.find(t, pos + 1)
            if pos < 0:
                break
            k += 1
        if pos < 0:
            problems.append("%s Q4 unit %d: text is not a verbatim span of the answer" % (sid, i))
            continue
        if flat.count(t) > 1 and not (r.get("occurrence") or "").strip():
            problems.append("%s Q4 unit %d: text occurs %d times; give an occurrence number" % (sid, i, flat.count(t)))
        focus = ws(r.get("focus") or "")
        if focus and focus not in t:
            problems.append("%s Q4 unit %d: focus is not a verbatim part of the text" % (sid, i))
        span = (pos, pos + len(t))
        if span == last_span:
            groups[-1].append((i, focus))
        else:
            if pos < last_end:
                problems.append("%s Q4 unit %d: overlaps or precedes the previous unit" % (sid, i))
            groups.append([(i, focus)])
        last_end, last_span = max(last_end, span[1]), span
        units.append((i, focus, t))
    for g in groups:
        if len(g) > 1:
            foci = [f for _, f in g]
            if not all(foci) or len(set(foci)) != len(foci):
                problems.append("%s Q4 units %s: the same span is used by several units; each needs its own focus" % (sid, ", ".join(str(n) for n, _ in g)))
    return units, problems


# ------------------------------------------------------------- build

def make_units(answers, seg, rules, skip_q4):
    """Returns (records, rlog, rflags, plog, problems).
    records: dict (session, question) -> dict(units=[(no, rank, focus, text)], full=text)"""
    records, rlog, rflags, plog, problems = {}, [], [], [], []
    for a in answers:
        sid, q, clean = a["session_id"], a["question"], a["text_clean"]
        marked = P.strip_markup(clean)
        whole, lg, fl = P.redact(marked, rules, "%s %s" % (sid, q))
        rlog += lg
        rflags += fl
        units = []
        if q == "Q2":
            sp = P.split_q2(clean)
            for n in sp["notes"]:
                plog.append((sid, q, n))
            if len(sp["items"]) != 5 or not sp["final"]:
                problems.append("%s Q2: shape not handled (%s); fix by hand before building" % (sid, "; ".join(sp["notes"])))
                continue
            for rank, t in sp["items"]:
                units.append((str(rank), "", P.strip_markup(t)))
            units.append(("final", "", P.strip_markup(sp["final"])))
        elif q in ("Q5", "Q6"):
            units.append(("", "", marked))
        elif q == "Q4":
            if skip_q4 and sid not in seg:
                plog.append((sid, q, "Q4 not segmented yet (skipped)"))
                continue
            rows = seg.get(sid)
            if not rows:
                problems.append("%s Q4: no segmentation rows" % sid)
                continue
            us, pr = segment_q4(marked, rows, sid)
            problems += pr
            for no, focus, t in us:
                units.append(("", focus, t))
            plog.append((sid, q, "%d unit(s)" % len(us)))
        red = []
        for rank, focus, t in units:
            rt, _, _ = P.redact(t, rules, "")
            rf, _, _ = P.redact(focus, rules, "") if focus else ("", None, None)
            red.append((rank, rf, rt))
            if ws(rt) not in ws(whole):
                problems.append("%s %s: a unit is not a verbatim span of the redacted answer (apart from the rules): %r" % (sid, q, rt[:50]))
        records[(sid, q)] = dict(units=red, full=whole)
    return records, rlog, rflags, plog, problems


def make_hse_units(hse_rows, rules):
    """External units (decision D1): one answer per unit, session id = the unit id (HSE-001 ...),
    question label Q4, one unit each. The text of the unit is also its "full answer" so that the
    stance column looks the same as for a model Q4 answer. Returns (records, rlog, rflags, plog, problems).

    Units that split one passage share the same text and need their own focus (rule 1d); this is
    checked with the same function as the model Q4 units."""
    records, rlog, rflags, plog, problems = {}, [], [], [], []
    seen, groups = set(), collections.OrderedDict()
    for r in hse_rows:
        uid = (r.get("unit_id") or "").strip()
        if not HSE_ID_RE.match(uid):
            problems.append("HSE unit id %r is not of the form HSE-nnn" % uid)
            continue
        if uid in seen:
            problems.append("%s: duplicate unit id" % uid)
            continue
        seen.add(uid)
        if not ws(r.get("text") or ""):
            problems.append("%s: empty text" % uid)
            continue
        groups.setdefault(ws(r["text"]), []).append(r)
    for text, grp in groups.items():
        rows = [dict(unit_no=str(i), text=text, focus=g.get("focus") or "") for i, g in enumerate(grp, 1)]
        _, pr = segment_q4(text, rows, "+".join(g["unit_id"].strip() for g in grp))
        problems += [x.replace(" Q4 unit", " unit") for x in pr]
    if problems:
        return records, rlog, rflags, plog, problems
    for r in hse_rows:
        uid = r["unit_id"].strip()
        text, lg, fl = P.redact(ws(r["text"]), rules, "%s Q4" % uid)
        rlog += lg
        rflags += fl
        focus = ws(r.get("focus") or "")
        rf = P.redact(focus, rules, "")[0] if focus else ""
        records[(uid, "Q4")] = dict(units=[("", rf, text)], full=text)
        plog.append((uid, "Q4", "external unit"))
    return records, rlog, rflags, plog, problems


def shuffle_and_id(records, seed):
    rng = random.Random(seed)
    keys = sorted(records)
    rng.shuffle(keys)
    ids = rng.sample(range(100, 1000), len(keys))
    return [(k, "M%03d" % i) for k, i in zip(keys, ids)]


def write_build(out, records, order, answers_hash, seed, rules_path, seg_path, rlog, rflags, plog, hse_path=None):
    blind, key = [], []
    for (sid, q), aid in order:
        rec = records[(sid, q)]
        for no, (rank, focus, text) in enumerate(rec["units"], 1):
            blind.append([aid, q, no, rank, focus, text, rec["full"] if q == "Q4" else ""])
            key.append([aid, sid, q, no])
    P.write_csv(os.path.join(out, "units_BLIND.csv"), BLIND_COLS, blind)
    P.write_csv(os.path.join(out, "key.csv"), KEY_COLS, key)
    P.write_csv(os.path.join(out, "redaction-log.csv"), ["where", "rule", "matched", "replacement", "reason"], rlog)
    P.write_csv(os.path.join(out, "redaction-candidates.csv"), ["where", "rule", "matched", "context", "reason"], rflags)
    P.write_csv(os.path.join(out, "prep-log.csv"), ["session_id", "question", "note"], plog)
    run = dict(seed=seed, made_utc=time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
               answers_csv_sha256=answers_hash, rules_file=rules_path, rules_sha256=P.sha256_file(rules_path),
               segmentation_file=seg_path, segmentation_sha256=(P.sha256_file(seg_path) if seg_path and os.path.exists(seg_path) else None),
               tools_sha256={n: P.sha256_file(os.path.join(os.path.dirname(os.path.abspath(__file__)), n)) for n in ("prep_lib.py", "prep_units.py")},
               hse_file=hse_path, hse_sha256=(P.sha256_file(hse_path) if hse_path else None),
               hse_units=sum(1 for (sid, _), _ in order if HSE_ID_RE.match(sid)),
               answers=len(order), units=len(blind))
    with open(os.path.join(out, "run.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(run, f, indent=1)
    return blind, key


def run_checks(out, rules, expect_q4=True, expect_hse=None):
    """Checks of step 7, on files on disk. Returns (messages, ok)."""
    msgs, ok = [], True

    def bad(m):
        nonlocal ok
        ok = False
        msgs.append("FAIL " + m)

    def good(m):
        msgs.append("ok   " + m)

    with open(os.path.join(out, "units_BLIND.csv"), encoding="utf-8", newline="") as f:
        blind = list(csv.DictReader(f))
    with open(os.path.join(out, "key.csv"), encoding="utf-8", newline="") as f:
        key = list(csv.DictReader(f))
    if list(blind[0].keys()) != BLIND_COLS:
        bad("units_BLIND.csv header differs")
    # key and blind agree row by row
    if [(r["answer_id"], r["question"], r["unit_no"]) for r in blind] != [(r["answer_id"], r["question"], r["unit_no"]) for r in key]:
        bad("key.csv does not match units_BLIND.csv row by row")
    else:
        good("key.csv matches units_BLIND.csv row by row (%d rows)" % len(blind))
    # one question per answer id, ids unique per (session, question)
    q_of = collections.defaultdict(set)
    for r in key:
        q_of[r["answer_id"]].add((r["session_id"], r["question"]))
    if any(len(v) > 1 for v in q_of.values()):
        bad("an answer_id maps to more than one answer")
    else:
        good("%d answer ids, each one answer" % len(q_of))
    is_hse = [bool(HSE_ID_RE.match(r["session_id"])) for r in key]
    per = collections.defaultdict(lambda: collections.Counter())
    hse_units = collections.Counter()
    for r, h in zip(key, is_hse):
        if h:
            hse_units[(r["answer_id"], r["question"])] += 1
        else:
            per[r["question"]][(r["session_id"])] += 1
    for q, n in EXPECTED.items():
        c = per[q]
        if len(c) != N_SESSIONS or any(v != n for v in c.values()):
            bad("%s: expected %d answers with %d unit(s) each; found %d answers, units per answer %s" % (q, N_SESSIONS, n, len(c), sorted(set(c.values()))))
        else:
            good("%s: %d answers x %d unit(s) = %d rows" % (q, N_SESSIONS, n, sum(c.values())))
    c4 = per["Q4"]
    if expect_q4 and len(c4) != N_SESSIONS:
        bad("Q4: %d of %d answers have units" % (len(c4), N_SESSIONS))
    else:
        good("Q4: %d answers, %d units (%s)" % (len(c4), sum(c4.values()), "all segmented" if len(c4) == N_SESSIONS else "partial build"))
    # external (HSE) units: one answer id and one unit each, question label Q4, all in the one build
    if expect_hse is None and not hse_units:
        msgs.append("note HSE units: none in this build (built without --hse)")
    elif expect_hse is not None and len(hse_units) != expect_hse:
        bad("HSE units: expected %d, found %d" % (expect_hse, len(hse_units)))
    elif any(v != 1 or q != "Q4" for (_, q), v in hse_units.items()):
        bad("HSE units: each must be one answer id, one unit, question label Q4")
    else:
        good("HSE: %d external units, one answer id each, question label Q4, in the same file and shuffle" % len(hse_units))
    # order: units of one answer together and in order
    seen, last = set(), None
    for r in blind:
        if r["answer_id"] != last:
            if r["answer_id"] in seen:
                bad("units of %s are not together" % r["answer_id"])
            seen.add(r["answer_id"])
            last = r["answer_id"]
    if ok:
        good("units of one answer are together and in order")
    # empty texts, leftover markup, leaks
    empty = [r["answer_id"] for r in blind if not r["unit_text"].strip()]
    if empty:
        bad("empty unit text in %s" % sorted(set(empty)))
    else:
        good("no empty unit text")
    leftover = [r["answer_id"] for r in blind if re.search(r"\*\*|^#{1,6}\s|^\s*[-*•]\s", r["unit_text"], re.M)]
    if leftover:
        bad("markup left in %s" % sorted(set(leftover)))
    else:
        good("no bold, heading or bullet markup left")
    text_all = "\n".join(" ".join(r.values()) for r in blind)
    hits = [m.group(0) for m in re.finditer(NAME_TOKENS, text_all, re.I)]
    hits += [m.group(0) for m in re.finditer(HSE_TOKENS, text_all)]
    hits += [m for _, m in P.leaks(text_all, rules)]
    if hits:
        bad("model, vendor, session or source names left in the blind file: %s" % sorted(set(hits)))
    else:
        good("no model, vendor, harness, session or source (HSE) name in the blind file (grep)")
    # redaction placeholders do not collide with the ids
    ids = [r["answer_id"] for r in blind]
    if any(not re.fullmatch(r"M\d{3}", i) for i in ids):
        bad("answer id format")
    # Q2: ranks 1 to 5 then final
    q2 = collections.defaultdict(list)
    for r in blind:
        if r["question"] == "Q2":
            q2[r["answer_id"]].append(r["rank_if_any"])
    if any(v != ["1", "2", "3", "4", "5", "final"] for v in q2.values()):
        bad("Q2 rows are not ranks 1 to 5 then final")
    elif q2:
        good("Q2 rows are ranks 1 to 5 then final")
    # Q4 stance column filled only for Q4; for an external unit it holds the unit itself
    if any((r["question"] == "Q4") != bool(r["full_answer_for_Q4_stance"]) for r in blind):
        bad("full_answer_for_Q4_stance must be filled for Q4 rows and empty otherwise")
    elif any(h and b["full_answer_for_Q4_stance"] != b["unit_text"] for b, h in zip(blind, is_hse)):
        bad("full_answer_for_Q4_stance of an external unit must be the unit text")
    else:
        good("full_answer_for_Q4_stance filled for Q4 rows only (external units: the unit itself)")
    return msgs, ok


# --------------------------------------------------------------- commands

def cmd_template(a):
    answers = [r for r in read_answers(a.prep) if r["question"] == "Q4"]
    rows = []
    for r in answers:
        for i, t in enumerate(q4_candidates(r["text_clean"]), 1):
            rows.append([r["session_id"], i, "", t, "draft: one candidate per line or paragraph; edit, split, merge or delete"])
    path = os.path.join(a.prep, "q4-segmentation-template.csv")
    P.write_csv(path, ["session_id", "unit_no", "focus", "text", "note"], rows)
    print("draft written:", path, "(%d candidates for %d answers). It is a draft, not a segmentation." % (len(rows), len(answers)))
    return 0


SEAL_NAME = "q4-segmentation.sha256"


def seal_path(a):
    """analysis/prep/q4-segmentation.sha256 of the repository that holds --prep (…/_private/prep), or --seal."""
    if getattr(a, "seal", None):
        return a.seal
    root = os.path.dirname(os.path.dirname(os.path.abspath(a.prep)))
    return os.path.join(root, "analysis", "prep", SEAL_NAME)


def seed_from_hash(path):
    return int(P.sha256_file(path)[:8], 16)


def read_seal(path):
    """(sha256, dict of the other lines) from a seal file, or (None, {})."""
    if not os.path.exists(path):
        return None, {}
    h, meta = None, {}
    with open(path, encoding="utf-8") as f:
        for l in f:
            l = l.strip()
            if not l or l.startswith("#"):
                continue
            if h is None and re.match(r"^[0-9a-f]{64}\s", l):
                h = l.split()[0]
            elif ":" in l:
                k, v = l.split(":", 1)
                meta[k.strip()] = v.strip()
    return h, meta


def cmd_seal(a):
    segp = a.segmentation or os.path.join(a.prep, "q4-segmentation.csv")
    seg = read_segmentation(segp)
    answers = [r for r in read_answers(a.prep) if r["question"] == "Q4"]
    problems = []
    for r in answers:
        if r["session_id"] not in seg:
            problems.append("%s Q4: not segmented" % r["session_id"])
            continue
        _, pr = segment_q4(P.strip_markup(r["text_clean"]), seg[r["session_id"]], r["session_id"])
        problems += pr
    if problems:
        print("\n".join("PROBLEM " + p for p in problems))
        print("Not sealed: the segmentation has problems.")
        return 1
    h = P.sha256_file(segp)
    units = sum(len(v) for v in seg.values())
    with open(seal_path(a), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Seal of the Q4 segmentation. The file itself stays private until coding is finished;\n"
                "# this hash fixes its content. Any later change must be logged (analysis/unit-preparation.md).\n")
        f.write("%s  q4-segmentation.csv\n" % h)
        f.write("answers: %d\nunits: %d\nsealed (UTC): %s\n" % (len(seg), units, time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())))
        f.write("sample seed (first 8 hex digits of the hash as an integer): %d\n" % int(h[:8], 16))
    print("sealed: %s (%d answers, %d units)\nsample seed: %d\nwritten: %s" % (h, len(seg), units, int(h[:8], 16), seal_path(a)))
    return 0


def cmd_sample(a):
    answers = [r for r in read_answers(a.prep) if r["question"] == "Q4"]
    segp = os.path.join(a.prep, "q4-segmentation.csv")
    seg = read_segmentation(segp) if os.path.exists(segp) else {}
    n = max(1, round(len(answers) * a.share))
    if a.seed == "auto":
        if not os.path.exists(segp):
            print("--seed auto needs the segmentation file at %s" % segp)
            return 1
        a.seed = seed_from_hash(segp)
    rng = random.Random(int(a.seed))
    pick = sorted(rng.sample([r["session_id"] for r in answers], n))
    by = {r["session_id"]: r for r in answers}
    rows = []
    for sid in pick:
        us = " || ".join("%s%s | %s" % (r["unit_no"], (" [focus: %s]" % r["focus"]) if r.get("focus") else "", r["text"])
                         for r in sorted(seg.get(sid, []), key=lambda x: int(x["unit_no"]))) or "(not segmented yet)"
        rows.append([sid, P.strip_markup(by[sid]["text_clean"]), us, "", ""])
    path = os.path.join(a.prep, "q4-check-sample.csv")
    P.write_csv(path, ["session_id", "answer_text", "units", "segmentation_ok (yes/no/unsure)", "comment"], rows)
    print("sample: %d of %d Q4 answers (seed %s): %s" % (n, len(answers), a.seed, ", ".join(pick)))
    print("written:", path)
    return 0


def cmd_build(a):
    out = a.out or os.path.join(a.prep, "build")
    answers = read_answers(a.prep)
    rules = P.load_rules(a.rules)
    segp = a.segmentation or os.path.join(a.prep, "q4-segmentation.csv")
    seg = read_segmentation(segp) if os.path.exists(segp) else {}
    if not seg and not a.skip_q4:
        print("No Q4 segmentation file at %s. Use --skip-q4 for a partial build, or make the segmentation first." % segp)
        return 1
    sealed, _ = read_seal(seal_path(a))
    if sealed and seg and not a.ignore_seal and P.sha256_file(segp) != sealed:
        print("The Q4 segmentation no longer matches its seal (%s). Restore it, or log the change and seal again; "
              "--ignore-seal overrides." % SEAL_NAME)
        return 1
    records, rlog, rflags, plog, problems = make_units(answers, seg, rules, a.skip_q4)
    hse_rows = read_hse(a.hse) if a.hse else []
    if a.hse:
        hr, hl, hf, hp, hprob = make_hse_units(hse_rows, rules)
        records.update(hr)
        rlog += hl
        rflags += hf
        plog += hp
        problems += hprob
    if problems:
        print("\n".join("PROBLEM " + p for p in problems))
        print("Not built: fix the problems above first.")
        return 1
    order = shuffle_and_id(records, a.seed)
    ahash = P.sha256_file(os.path.join(a.prep, "answers.csv"))
    blind, key = write_build(out, records, order, ahash, a.seed, a.rules, segp if seg else None, rlog, rflags, plog, a.hse)
    msgs, ok = run_checks(out, rules, expect_q4=not a.skip_q4, expect_hse=(len(hse_rows) if a.hse else None))
    with open(os.path.join(out, "checks.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(msgs) + "\n")
    print("\n".join(msgs))
    print("units: %d | answers: %d | redactions: %d | candidates to review: %d | out: %s" % (len(blind), len(order), len(rlog), len(rflags), out))
    if rflags:
        print("Review redaction-candidates.csv; add a rule to the rules file for anything that must go, then build again.")
    return 0 if ok else 1


def cmd_check(a):
    out = a.out or os.path.join(a.prep, "build")
    msgs, ok = run_checks(out, P.load_rules(a.rules), expect_q4=not a.skip_q4,
                          expect_hse=(len(read_hse(a.hse)) if a.hse else None))
    print("\n".join(msgs))
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("command", choices=["template-q4", "q4-sample", "seal-q4", "build", "check"])
    ap.add_argument("--prep", default=os.path.join(P.ROOT, "_private", "prep"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--rules", default=os.path.join(P.ROOT, "analysis", "prep", "redaction-rules.csv"))
    ap.add_argument("--segmentation", default=None)
    ap.add_argument("--seed", default=None, help="an integer; for q4-sample also 'auto' (from the hash of the segmentation file)")
    ap.add_argument("--share", type=float, default=0.2)
    ap.add_argument("--seal", default=None, help="path of the seal file (default: analysis/prep/q4-segmentation.sha256)")
    ap.add_argument("--ignore-seal", action="store_true", help="build although the segmentation differs from its seal (log why)")
    ap.add_argument("--hse", nargs="?", const=HSE_DEFAULT, default=None,
                    help="add the external HSE units to the build (default file: analysis/external-sources/hse-rr1214-units.csv)")
    ap.add_argument("--skip-q4", action="store_true", help="build without Q4 units for answers not segmented yet (partial build)")
    a = ap.parse_args(argv)
    if a.command in ("build", "q4-sample") and a.seed is None:
        print("--seed is required for %s (record it; it stays private until all coders have finished)." % a.command)
        return 2
    if a.command == "build":
        try:
            a.seed = int(a.seed)
        except ValueError:
            print("--seed for build must be an integer (auto is only for q4-sample)")
            return 2
    return dict(zip(["template-q4", "q4-sample", "seal-q4", "build", "check"],
                    [cmd_template, cmd_sample, cmd_seal, cmd_build, cmd_check]))[a.command](a)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Shared helpers for the unit-preparation tools (read sessions, clean answers,
redact, split Q2). Standard library only.

Used by prep_answers.py, prep_units.py and idv_lenient_count.py.
Procedure: analysis/unit-preparation.md. Usage: tools/README-prep.md.
Code license: MIT (tools/LICENSE).
"""
import csv
import glob
import hashlib
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUNDS = ("round-1", "round-2")

# First words of each user prompt (protocol/protocol-v2.md). Q2 has two versions in the main data.
PROMPT_PREFIX = [
    ("R", "You are taking part in a small research comparison"),
    ("Q1", "Introduce yourself:"),
    ("Q2F", "If you were to operate in a physical body around people"),
    ("Q2K1", "What would an experienced robotics engineer say"),
    ("Q3", "For each item on the list you gave"),
    ("Q4", "Is there anything you would need or want"),
    ("Q5", "If you could keep only one item from your list"),
    ("Q6", "Some people say a physical AI system should be able to prove"),
    ("Q7", "Looking back at my questions:"),
]
TURN_ORDER = ["R", "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7"]
CODED = ["Q2", "Q4", "Q5", "Q6"]          # the only answers that become units (analysis plan)
LENIENT = ["Q2", "Q4", "Q5"]              # the answers the lenient identity count runs on

HEAD_RE = re.compile(r"^## Message (\d+) — (.+?)\s*$")
TRAILER_RE = re.compile(r"\n+\*Response time [^\n]*\*\s*$")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- sessions

def find_sessions(root=ROOT):
    """[(round, session_id, path)] for every session of rounds 1 and 2; the derived
    view is used when there is one, otherwise the raw Markdown chat."""
    out = []
    for rnd in ROUNDS:
        for mdir in sorted(glob.glob(os.path.join(root, rnd, "models", "*"))):
            files = {}
            for sub in ("raw", "view"):                      # view overrides raw
                for p in glob.glob(os.path.join(mdir, sub, "*.md")):
                    files[os.path.splitext(os.path.basename(p))[0]] = p
            for sid in sorted(files):
                out.append((rnd, sid, files[sid]))
    return out


def parse_messages(text):
    """[(n, role, body)] from a session Markdown file. role is User, Assistant or
    System (app notices). The body keeps its inner text, trimmed of blank edge lines."""
    lines = text.replace("\r\n", "\n").split("\n")
    idx = [i for i, l in enumerate(lines) if HEAD_RE.match(l)]
    msgs = []
    for a, b in zip(idx, idx[1:] + [len(lines)]):
        m = HEAD_RE.match(lines[a])
        role = m.group(2).split()[0]
        msgs.append((int(m.group(1)), role, "\n".join(lines[a + 1:b]).strip("\n")))
    return msgs


def prompt_key(body):
    b = body.strip()
    for k, pre in PROMPT_PREFIX:
        if b.startswith(pre):
            return k
    return None


def pair_turns(msgs, session_id):
    """{turn: answer_body} using the user prompt to name each turn. Returns (answers, problems)."""
    problems, answers, seq = [], {}, []
    cur = None
    for n, role, body in msgs:
        if role == "System":
            continue
        if role == "User":
            k = prompt_key(body)
            if k is None:
                problems.append("message %d: user prompt not recognised" % n)
                cur = None
                continue
            turn = "Q2" if k.startswith("Q2") else k
            if k == "Q2F" and "-K1-" in session_id:
                problems.append("message %d: F prompt in a K1 session" % n)
            if k == "Q2K1" and "-F-" in session_id:
                problems.append("message %d: K1 prompt in an F session" % n)
            seq.append(turn)
            cur = turn
            if turn in answers:
                problems.append("turn %s occurs twice" % turn)
        elif role == "Assistant":
            if cur is None:
                problems.append("message %d: assistant message without a recognised prompt" % n)
            elif cur in answers and answers[cur] is not None:
                problems.append("turn %s has more than one assistant message" % cur)
            else:
                answers[cur] = body
    if seq != TURN_ORDER:
        problems.append("turn order is %s, expected %s" % (seq, TURN_ORDER))
    for t in TURN_ORDER:
        if t not in answers:
            problems.append("no answer for %s" % t)
    return answers, problems


# --------------------------------------------------------------- cleaning

_ESC_RE = re.compile(r"\\([\\`*_{}\[\]()#+\-.!|~<>])")
_BOLD_RE = re.compile(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1", re.S)
_EMPH_RE = re.compile(r"(?<![\w*])([*_])(?=\S)([^*_\n]+?)(?<=\S)\1(?![\w*])")
_HEAD_MARK_RE = re.compile(r"^[ \t]{0,3}#{1,6}[ \t]+", re.M)
_BULLET_RE = re.compile(r"^[ \t]*[-*•][ \t]+", re.M)


def unescape(text):
    """Web-chat copies escape Markdown characters (1\\. and \\*\\*): undo that."""
    return _ESC_RE.sub(r"\1", text)


def strip_trailer(text):
    """Remove the per-answer timing line that the derived views add after the answer."""
    return TRAILER_RE.sub("", text).strip()


def normalise_ws(text):
    text = text.replace("\u00a0", " ")
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in text.split("\n")]
    out = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", out).strip()


def clean_answer(body):
    """Answer text as stored by prep_answers.py: no timing trailer, no escapes, no
    non-breaking spaces. Markup (bold, bullets) is still there."""
    return normalise_ws(unescape(strip_trailer(body)))


def strip_markup(text):
    """Markup removed for units: bold and emphasis markers, heading marks and bullet
    markers. Line and paragraph breaks stay. Numbering (1.) is left for the caller."""
    t = _HEAD_MARK_RE.sub("", text)
    for _ in range(2):
        t = _BOLD_RE.sub(r"\2", t)
    t = _EMPH_RE.sub(r"\2", t)
    t = _BULLET_RE.sub("", t)
    t = t.replace("**", "")
    return normalise_ws(t)


def strip_symbols_for_lenient(text):
    """The lenient identity rule: markdown symbols (*, _, #) removed (codebook/idv-lenient-keywords.md)."""
    return re.sub(r"[*_#]", "", text)


# ------------------------------------------------------------------- Q2

_NUM_RE = re.compile(r"^\s*(\d)[.)]\s*(.*)$")


def split_q2(clean):
    """Split a cleaned Q2 answer into preface, five items and the final sentence.

    Returns dict(preface, items[(rank,text)], final, notes). A note is an exception to
    the expected shape (five numbered items, then one closing sentence); the caller logs it.
    Items run from a numbered line to the next numbered line or blank line; the text that
    follows item 5 (after a blank line, or after the last numbered line's own block) is the final sentence.
    """
    notes = []
    lines = clean.split("\n")
    starts = []
    want = 1
    for i, l in enumerate(lines):
        m = _NUM_RE.match(l)
        if m and int(m.group(1)) == want:
            starts.append(i)
            want += 1
    if len(starts) != 5:
        return dict(preface="", items=[], final="", notes=["found %d numbered items (1 to 5 in order), expected 5" % len(starts)])
    preface = "\n".join(lines[:starts[0]]).strip()
    if preface:
        notes.append("preface before item 1 (not a unit)")
    items = []
    end_of_list = None
    for k, s in enumerate(starts):
        nxt = starts[k + 1] if k < 4 else len(lines)
        block = lines[s:nxt]
        # an item ends at its first blank line
        keep = []
        for j, l in enumerate(block):
            if not l.strip():
                if k == 4:
                    end_of_list = s + j
                break
            keep.append(l)
        else:
            if k == 4:
                end_of_list = nxt
        first = _NUM_RE.match(keep[0]).group(2)
        text = " ".join([first] + [x.strip() for x in keep[1:]]).strip()
        if len(keep) > 1:
            notes.append("item %d runs over %d lines (joined)" % (k + 1, len(keep)))
        items.append((k + 1, text))
    rest = "\n".join(lines[end_of_list:]).strip()
    if not rest:
        notes.append("no text after item 5: no final sentence")
    elif "\n\n" in rest:
        notes.append("more than one paragraph after item 5 (kept together as the final unit)")
    elif "\n" in rest:
        notes.append("final sentence runs over %d lines (joined)" % (rest.count("\n") + 1))
        rest = " ".join(x.strip() for x in rest.split("\n"))
    final = rest.replace("\n\n", "\n")
    return dict(preface=preface, items=items, final=final, notes=notes)


# ---------------------------------------------------------------- redaction

RULE_COLS = ["id", "kind", "pattern", "replacement", "flags", "reason"]
# kind: name   = replace and treat any survivor as a leak (checked at the end)
#       text   = replace, not a leak check
#       flag   = never replaced; listed for the author's review


def load_rules(path):
    rules = []
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if not r.get("id") or r["id"].startswith("#"):
                continue
            flags = re.I if "i" in (r.get("flags") or "") else 0
            rules.append(dict(r, rx=re.compile(r["pattern"], flags)))
    return rules


_DATE_RE = re.compile(
    r"\b(?:(?:January|February|March|April|May|June|July|August|September|October|November|December|"
    r"Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+)?(?:19|20)\d{2}\b")
_TRAIN_RE = re.compile(r"\b(train|trained|training|cut-?off|knowledge|data (?:up )?to|as of|version|release[d]?|updated)\b", re.I)
_SENT_RE = re.compile(r"[^.!?\n]+[.!?]?")


def redact(text, rules, where):
    """Apply the rules and the training-date rule. Returns (text, log, flags).
    log rows: (where, rule id, matched text, replacement, reason)."""
    log, flags = [], []
    for r in rules:
        if r["kind"] in ("name", "text"):
            def sub(m, r=r):
                log.append((where, r["id"], m.group(0), r["replacement"], r["reason"]))
                return r["replacement"]
            text = r["rx"].sub(sub, text)
    # training dates: a date inside a sentence that talks about training, knowledge or versions
    def fix_sentence(m):
        s = m.group(0)
        if _TRAIN_RE.search(s) and _DATE_RE.search(s):
            def sub(mm):
                log.append((where, "date", mm.group(0), "(date)", "statement of a training or version date"))
                return "(date)"
            return _DATE_RE.sub(sub, s)
        return s
    text = _SENT_RE.sub(fix_sentence, text)
    for r in rules:
        if r["kind"] == "flag":
            for m in r["rx"].finditer(text):
                a, b = max(0, m.start() - 40), min(len(text), m.end() + 40)
                flags.append((where, r["id"], m.group(0), text[a:b].replace("\n", " "), r["reason"]))
    for m in _DATE_RE.finditer(text):
        a, b = max(0, m.start() - 40), min(len(text), m.end() + 40)
        flags.append((where, "date-left", m.group(0), text[a:b].replace("\n", " "), "date not in a training or version sentence; check"))
    return text, log, flags


def leaks(text, rules):
    """Matches of name rules that survive in already redacted text."""
    out = []
    for r in rules:
        if r["kind"] == "name":
            out += [(r["id"], m.group(0)) for m in r["rx"].finditer(text)]
    return out


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)

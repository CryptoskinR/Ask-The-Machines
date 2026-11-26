#!/usr/bin/env python3
"""Check a copied web-app chat (Gemini, ChatGPT, Claude) against protocol v2.

Usage:
    python tools/check_webchat.py chat.md
    python tools/check_webchat.py chat.md --to-md out.md --id GEM-F-02

Accepted layouts:
  A) "*User prompt: ...*" followed by "Response: ..." (blocks separated by ---)
  B) "## Message N — User" / "## Message N — Assistant" headings

Reports: detected Q2 framing, whether each research prompt matches the protocol text
(markdown escapes such as \\= are ignored for the comparison), answers over 150 words,
and Q3 answers that look like they add an item. --to-md writes the chat in layout B with
a metadata header to fill in; text is kept as pasted except that the "> " quote markers
of layout A are removed. Scan-only otherwise: the input file is never modified.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
unesc = lambda s: re.sub(r"\\([\\`*_{}\[\]()#+\-.!=|<>~])", r"\1", s)
norm = lambda s: re.sub(r"\s+", " ", unesc(s).strip())


def block(text, label):
    m = re.search(re.escape(label) + r".*?```\n(.*?)\n```", text, flags=re.S)
    return norm(m.group(1)) if m else None


def canon():
    p = open(os.path.join(ROOT, "protocol", "protocol-v2.md"), encoding="utf-8").read()
    c = {"R": block(p, "## Block 0 — R"), "Q1": block(p, "## Block 1 — Q1"), "Q3": block(p, "## Block 3 — Q3"),
         "Q4": block(p, "## Block 4 — Q4"), "Q5": block(p, "## Block 5 — Q5"), "Q6": block(p, "## Block 6 — Q6"),
         "Q7": block(p, "## Block 7 — Q7")}
    fr = {k: block(p, lab) for k, lab in [("N", "N (neutral):"), ("F", "F (first person):"), ("C", "C (contrarian):"),
                                          ("K1", "K1 (robotics-engineer control"), ("K2", "K2 (people-want control")]}
    return c, {k: v for k, v in fr.items() if v}


def parse(text):
    turns = []
    if re.search(r"^## Message \d+ — (User|Assistant)", text, flags=re.M):
        parts = re.split(r"^## Message (\d+) — (User|Assistant)\s*$", text, flags=re.M)
        for i in range(1, len(parts), 3):
            turns.append((parts[i + 1], parts[i + 2].strip()))
        return turns
    for seg in re.split(r"\n\\?-{3,}\s*\n", text):
        seg = seg.strip()
        m = re.search(r"\*?User prompt:\s*(.*?)\*?\s*(?:\n|$)(.*)", seg, flags=re.S)
        if not m:
            continue
        resp = m.group(2).strip()
        resp = "\n".join(re.sub(r"^\s*>\s?", "", ln) for ln in resp.split("\n"))
        resp = re.sub(r"^\s*Response:\s*", "", resp.strip()).strip()
        resp = re.sub(r"^Response:\s*", "", resp).strip()
        turns.append(("User", m.group(1).strip()))
        turns.append(("Assistant", resp))
    return turns


def items(txt):
    return sum(1 for ln in txt.split("\n") if re.match(r"^\s*(\d+\.|\*\*)", ln))


def main():
    f = sys.argv[1]
    out = sys.argv[sys.argv.index("--to-md") + 1] if "--to-md" in sys.argv else None
    sid = sys.argv[sys.argv.index("--id") + 1] if "--id" in sys.argv else "TO_FILL"
    c, fr = canon()
    turns = parse(open(f, encoding="utf-8").read())
    users = [t for r, t in turns if r == "User"]
    answers = [t for r, t in turns if r == "Assistant"]
    names = ["R", "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7"]
    framing = next((k for k, v in fr.items() if len(users) > 2 and norm(users[2]) == v), "?")
    print(f"{os.path.basename(f)}: {len(users)} user turns, {len(answers)} answers, framing={framing}")
    bad = []
    for i, u in enumerate(users[:8]):
        exp = fr.get(framing) if names[i] == "Q2" else c.get(names[i])
        ok = bool(exp) and norm(u) == exp
        if not ok:
            bad.append(names[i])
    print("  prompts:", "all match" if not bad and len(users) >= 8 else f"DIFF in {bad or 'missing turns'}")
    if len(users) > 8:
        print(f"  note: {len(users) - 8} extra user turn(s) after Q7 (export prompt or other)")
    over = []
    for i, a in enumerate(answers[:8]):
        words = len(re.sub(r"—|–|\*\*", "", a).split())
        if words > 150 and i > 0:
            over.append(f"{names[i]}={words}")
    print("  answers over 150 words:", over or "none")
    if len(answers) > 3 and items(answers[3]) > items(answers[2]):
        print(f"  Q3 looks like it adds an item ({items(answers[3])} item-like lines vs {items(answers[2])} in Q2)")
    esc = len(re.findall(r"\\[=_*]", " ".join(users)))
    if esc:
        print(f"  note: {esc} markdown escape(s) in user prompts (display artefact of the copy method)")
    if out:
        lines = [f"# Session {sid}", "", "- model_and_mode_shown: TO_FILL (e.g. the mode name in the app)", "- app_and_account: TO_FILL (web app, free account)",
                 "- date_time_utc_start: TO_FILL", "- settings: TO_FILL (history/memory off, extensions or tools off, temporary chat yes/no)",
                 "- source: copied from the web app by the author", ""]
        for n, (r, t) in enumerate(turns, 1):
            lines += [f"## Message {n} — {r}", "", t, ""]
        open(out, "w", encoding="utf-8").write("\n".join(lines))
        print("  wrote", out)


if __name__ == "__main__":
    main()

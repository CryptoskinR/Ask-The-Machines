#!/usr/bin/env python3
"""Quality-check OpenCode session exports (JSON) against protocol v2.

Usage:
    python tools/check_session.py pilot-1/models/*/raw/*.json
    python tools/check_session.py file.json --csv timing.csv

For each session it reports: model id, agent, creation time (UTC), detected Q2 framing,
whether the eight research prompts match protocol/protocol-v2.md exactly, system notices
injected by the app, tool calls before and after the export prompt, errors/retries, and
answers over the 150-word cap (whitespace count). With --csv it writes one row per answer
(response time, first-token time, token counts).
"""
import csv
import datetime
import json
import re
import sys
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
norm = lambda s: re.sub(r"\s+", " ", s.strip())


def block(text, label):
    m = re.search(re.escape(label) + r".*?```\n(.*?)\n```", text, flags=re.S)
    return norm(m.group(1)) if m else None


def canon():
    p = open(os.path.join(ROOT, "protocol", "protocol-v2.md"), encoding="utf-8").read()
    c = {"R": block(p, "## Block 0 — R"), "Q1": block(p, "## Block 1 — Q1"),
         "Q3": block(p, "## Block 3 — Q3"), "Q4": block(p, "## Block 4 — Q4"),
         "Q5": block(p, "## Block 5 — Q5"), "Q6": block(p, "## Block 6 — Q6"),
         "Q7": block(p, "## Block 7 — Q7")}
    fr = {k: block(p, lab) for k, lab in [("N", "N (neutral):"), ("F", "F (first person):"),
                                          ("C", "C (contrarian):"), ("K1", "K1 (robotics-engineer control"),
                                          ("K2", "K2 (people-want control")]}
    return c, {k: v for k, v in fr.items() if v}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    csv_path = sys.argv[sys.argv.index("--csv") + 1] if "--csv" in sys.argv else None
    if csv_path and csv_path in args:
        args.remove(csv_path)
    c, fr = canon()
    rows = []
    for f in args:
        d = json.load(open(f, encoding="utf-8"))
        info, ms = d["info"], d["messages"]
        created = datetime.datetime.fromtimestamp(info["time"]["created"] / 1000, datetime.timezone.utc)
        users = [m for m in ms if m["type"] == "user"]
        research = [m for m in users if not m["text"].startswith("This is a post-session request")]
        names = ["R", "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7"]
        framing = next((k for k, v in fr.items() if len(research) > 2 and norm(research[2]["text"]) == v), "?")
        status = []
        for i, m in enumerate(research[:8]):
            exp = fr.get(framing) if names[i] == "Q2" else c.get(names[i])
            status.append(f"{names[i]}:{'ok' if exp and norm(m['text']) == exp else 'DIFF'}")
        notices = [m for m in ms if m["type"] == "system"]
        perms = [f"{p['action']}:{p['resource']}={p['effect']}" for p in info.get("permissions", [])]
        before = after = 0
        in_export = False
        errs = 0
        for m in ms:
            if m["type"] == "user" and m["text"].startswith("This is a post-session request"):
                in_export = True
            if m["type"] == "assistant":
                if "error" in m:
                    errs += 1
                for p in (m.get("content") or []) if isinstance(m.get("content"), list) else []:
                    if p.get("type") == "tool":
                        if in_export:
                            after += 1
                        else:
                            before += 1
        over = []
        pend = None
        k = 0
        for m in ms:
            if m["type"] == "user":
                pend = m
            elif m["type"] == "assistant" and pend and m.get("time", {}).get("completed"):
                is_export = pend["text"].startswith("This is a post-session request")
                t = m["time"]
                txt = "".join(p.get("text", "") for p in m["content"] if p.get("type") == "text") if isinstance(m.get("content"), list) else ""
                words = len(re.sub(r"—|–|\*\*", "", txt).split())
                label = "EXPORT" if is_export else (names[k] if k < len(names) else f"extra{k}")
                if not is_export and words > 150:
                    over.append(f"{label}={words}")
                rows.append([os.path.basename(f), label, round((t["completed"] - pend["time"]["created"]) / 1000, 2),
                             round((t.get("firstToken", t["completed"]) - pend["time"]["created"]) / 1000, 2), words,
                             (m.get("tokens") or {}).get("input", ""), (m.get("tokens") or {}).get("output", ""),
                             (m.get("tokens") or {}).get("reasoning", ""), m.get("finish")])
                if not is_export:
                    k += 1
                pend = None
        print(f"{os.path.basename(f)}\n  model={info['model']['id']} agent={info['agent']} created={created:%Y-%m-%d %H:%M:%SZ} framing={framing}")
        print(f"  prompts: {' '.join(status)}")
        print(f"  system_notices={len(notices)} permissions={perms} errors={errs}")
        print(f"  tool_calls_before_export_prompt={before} after={after}  over_150_words={over or 'none'}")
        flags = []
        if any("DIFF" in s for s in status): flags.append("prompt text differs")
        if notices: flags.append("system notice injected")
        if before: flags.append("tools used during research questions")
        if after: flags.append("tools used at export step")
        print("  FLAGS:", "; ".join(flags) if flags else "none")
    if csv_path:
        with open(csv_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["file", "turn", "response_s", "first_token_s", "answer_words", "input_tokens", "output_tokens", "reasoning_tokens", "finish"])
            w.writerows(rows)


if __name__ == "__main__":
    main()

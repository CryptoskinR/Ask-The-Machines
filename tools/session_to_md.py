#!/usr/bin/env python3
"""Make a readable Markdown view of an OpenCode session export (JSON).

Usage:
    python tools/session_to_md.py <session.json> <out.md> --id DSK-F-01

The Markdown is a derived view. The JSON stays the research record: it alone holds
the reasoning text, the full text of app notices and the raw token fields. Nothing is
hidden: app notices (messages of type "system") and tool calls are marked in the header
and in the message list, and the header carries the SHA-256 of the JSON the view came from.
"""
import datetime
import hashlib
import json
import re
import sys


def utc(ms):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def main():
    if len(sys.argv) < 3:
        sys.exit("usage: python tools/session_to_md.py <session.json> <out.md> --id <SESSION-ID>")
    src, dst = sys.argv[1], sys.argv[2]
    sid = sys.argv[sys.argv.index("--id") + 1] if "--id" in sys.argv else "TO_FILL"
    raw = open(src, "rb").read()
    d = json.loads(raw.decode("utf-8"))
    info, ms = d["info"], d["messages"]
    sha = hashlib.sha256(raw).hexdigest()

    notices, tool_calls = [], 0
    for m in ms:
        if m["type"] == "system":
            txt = m.get("text", "")
            kind = ("tool namespaces no longer available" if "no longer available" in txt
                    else "new tools available" if "New tools are available" in txt else "other")
            notices.append((kind, len(txt)))
        if m["type"] == "assistant" and isinstance(m.get("content"), list):
            tool_calls += sum(1 for p in m["content"] if p.get("type") == "tool")
    perms = ", ".join(f"{p['action']}:{p['resource']}={p['effect']}" for p in info.get("permissions", [])) or "none recorded"
    tok = {"input": 0, "output": 0, "reasoning": 0, "cache_read": 0}
    for m in ms:
        if m["type"] == "assistant" and m.get("tokens"):
            t = m["tokens"]
            tok["input"] += t.get("input", 0)
            tok["output"] += t.get("output", 0)
            tok["reasoning"] += t.get("reasoning", 0)
            tok["cache_read"] += t.get("cache", {}).get("read", 0)

    L = [f"# Session {sid}", "",
         f"- model: {info['model']['id']} (provider: {info['model']['providerID']})",
         f"- agent: {info['agent']}",
         f"- created: {utc(info['time']['created'])}",
         f"- permissions recorded in the session: {perms}",
         f"- app notices (system messages): {len(notices)}" + (" (" + "; ".join(f"{k}, {n} characters" for k, n in notices) + ")" if notices else ""),
         f"- tool calls: {tool_calls}",
         f"- tokens summed over answers: input {tok['input']}, output {tok['output']}, reasoning {tok['reasoning']}, cache read {tok['cache_read']}",
         f"- source JSON SHA-256: {sha}",
         "- note: derived view; the JSON is the record (reasoning text and full notice text are only there)", ""]
    n = 0
    pending_user = None
    for m in ms:
        t = m["type"]
        if t == "user":
            n += 1
            pending_user = m
            L += [f"## Message {n} — User", "", m["text"].strip(), ""]
        elif t == "assistant":
            n += 1
            txt = "".join(p.get("text", "") for p in m["content"] if p.get("type") == "text") if isinstance(m.get("content"), list) else ""
            tools = [p for p in m["content"] if p.get("type") == "tool"] if isinstance(m.get("content"), list) else []
            L += [f"## Message {n} — Assistant", "", txt.strip() or "[no text]", ""]
            for p in tools:
                L += [f"*Tool call: {p.get('name')}*", ""]
            tm = m.get("time", {})
            if tm.get("completed") and pending_user:
                rt = (tm["completed"] - pending_user["time"]["created"]) / 1000
                ft = (tm.get("firstToken", tm["completed"]) - pending_user["time"]["created"]) / 1000
                tk = m.get("tokens") or {}
                L += [f"*Response time {rt:.2f} s, first token {ft:.2f} s; tokens in {tk.get('input', '?')}, out {tk.get('output', '?')}, reasoning {tk.get('reasoning', '?')}*", ""]
        elif t == "system":
            n += 1
            txt = m.get("text", "")
            kind = ("tool namespaces no longer available" if "no longer available" in txt
                    else "new tools available" if "New tools are available" in txt else "other")
            L += [f"## Message {n} — System (app notice)", "",
                  f"[Notice from the app, {len(txt)} characters, type: {kind}. Full text in the JSON.]", ""]
    open(dst, "w", encoding="utf-8").write("\n".join(L).rstrip() + "\n")
    print(f"wrote {dst} ({n} messages)")


if __name__ == "__main__":
    main()

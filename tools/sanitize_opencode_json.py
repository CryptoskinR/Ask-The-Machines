#!/usr/bin/env python3
"""Sanitise an OpenCode session export (JSON) before it goes into the repo.

Usage:
    python tools/sanitize_opencode_json.py <input.json> <output.json>

What it does (and nothing else):
1. Local paths under a user folder (a drive letter followed by Users, or /home/<name>,
   /Users/<name>) and drive-letter paths with an elided middle are cut down to the
   relative form: everything before the last path segment is removed and replaced by
   "..\\" (Windows) or "../" (Unix), e.g. ..\\file.md. A bare user folder becomes "..".
   Absolute paths on any other drive letter are cut the same way (quoted paths may contain
   spaces), and the session folder field (info.location.directory) always becomes "..".
   If a drive-letter path is still present afterwards the script stops with an error.
2. Any leftover occurrence of the discovered user name is replaced by "USER".
3. Tool outputs ("state.content") of tool calls made after the post-session export
   prompt are replaced by a placeholder, because they can list unrelated local files.
   Research-phase content, timestamps, token counts and reasoning text are untouched.

Prints a JSON report (counts and SHA-256 of the original) to stdout. The report never
contains the user name or any original path.
"""
import hashlib
import json
import re
import sys

WIN = re.compile(r'[A-Za-z]:[\\/]+Users[\\/]+(?P<user>[^\\/\s"\'`<>|*?:]+)(?P<rest>(?:[\\/]+[^\\/\s"\'`<>|*?]+)*)')
NIX = re.compile(r'(?<![\w.])/(?:mnt/[a-z]/)?(?:Users|home)/(?P<user>[^/\s"\'`<>|*?:]+)(?P<rest>(?:/[^/\s"\'`<>|*?]+)*)')
ELL = re.compile(r'[A-Za-z]:[\\/]+\.{3}(?P<rest>(?:[\\/]+[^\\/\s"\'`<>|*?]+)*)')
DRV_Q = re.compile(r'(?P<q>["\'`])(?P<path>[A-Za-z]:[\\/][^"\'`\n]*)(?P=q)')
DRV = re.compile(r'(?<![A-Za-z0-9])[A-Za-z]:[\\/]+[^\s"\'`<>|*?]+')
LEFT = re.compile(r'(?<![A-Za-z0-9])[A-Za-z]:[\\/]+[^\s"\'`<>|*?\\/]')
EXPORT_PROMPT_START = "This is a post-session request"
PLACEHOLDER = "[redacted: post-session export step; output could list unrelated local files]"


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: python tools/sanitize_opencode_json.py <input.json> <output.json>  (two paths are required)")
    src, dst = sys.argv[1], sys.argv[2]
    raw = open(src, "rb").read()
    data = json.loads(raw.decode("utf-8"))
    users, counts = set(), {"win_paths": 0, "unix_paths": 0, "leftover_user": 0, "tool_outputs_redacted": 0}

    def repl_win(m):
        users.add(m.group("user"))
        counts["win_paths"] += 1
        parts = [p for p in re.split(r"[\\/]+", m.group("rest")) if p]
        return "..\\" + parts[-1] if parts else ".."

    def repl_nix(m):
        users.add(m.group("user"))
        counts["unix_paths"] += 1
        parts = [p for p in m.group("rest").split("/") if p]
        return "../" + parts[-1] if parts else ".."

    def repl_ell(m):
        counts["win_paths"] += 1
        parts = [p for p in re.split(r"[\\/]+", m.group("rest")) if p]
        return "..\\" + parts[-1] if parts else ".."

    def last_segment(path):
        parts = [p for p in re.split(r"[\\\\/]+", path) if p]
        return parts[-1] if parts else ""

    def repl_drv_q(m):
        counts["win_paths"] += 1
        return m.group("q") + "..\\" + last_segment(m.group("path")) + m.group("q")

    def repl_drv(m):
        counts["win_paths"] += 1
        return "..\\" + last_segment(m.group(0))

    def clean(s):
        s = WIN.sub(repl_win, s)
        s = DRV_Q.sub(repl_drv_q, s)
        s = ELL.sub(repl_ell, s)
        s = DRV.sub(repl_drv, s)
        return NIX.sub(repl_nix, s)

    def walk(o):
        if isinstance(o, str):
            return clean(o)
        if isinstance(o, list):
            return [walk(x) for x in o]
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items()}
        return o

    # redact tool outputs after the export prompt (before path cleaning so nothing leaks)
    in_export = False
    for m in data.get("messages", []):
        if m.get("type") == "user" and str(m.get("text", "")).startswith(EXPORT_PROMPT_START):
            in_export = True
        if in_export and m.get("type") == "assistant" and isinstance(m.get("content"), list):
            for part in m["content"]:
                st = part.get("state") if part.get("type") == "tool" else None
                if isinstance(st, dict) and "content" in st:
                    st["content"] = [{"type": "text", "text": PLACEHOLDER}]
                    counts["tool_outputs_redacted"] += 1

    loc = data.get("info", {}).get("location")
    if isinstance(loc, dict) and "directory" in loc:
        loc["directory"] = ".."
        counts["win_paths"] += 1

    data = walk(data)
    text = json.dumps(data, ensure_ascii=False, indent=1)
    for u in users:
        text, n = re.subn(r"(?<![A-Za-z0-9])" + re.escape(u) + r"(?![A-Za-z0-9])", "USER", text, flags=re.I)
        counts["leftover_user"] += n
    json.loads(text)  # must still be valid JSON
    left = []

    def scan(o):
        if isinstance(o, str):
            for m in LEFT.finditer(o):
                left.append(o[max(0, m.start() - 15): m.end() + 25].replace("\n", " "))
        elif isinstance(o, list):
            for x in o:
                scan(x)
        elif isinstance(o, dict):
            for v in o.values():
                scan(v)

    scan(data)
    if left:
        for ctx in left[:5]:
            print("leftover context:", ctx, file=sys.stderr)
        sys.exit(f"ERROR: {len(left)} drive-letter path(s) still present; nothing was written. Check the file by hand.")
    open(dst, "w", encoding="utf-8").write(text + "\n")
    report = {"original_sha256": hashlib.sha256(raw).hexdigest(),
              "sanitized_sha256": hashlib.sha256((text + "\n").encode("utf-8")).hexdigest(), **counts}
    print(json.dumps(report))


if __name__ == "__main__":
    main()

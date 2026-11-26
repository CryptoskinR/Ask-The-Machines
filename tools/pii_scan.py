#!/usr/bin/env python3
"""Scan the repository for personal data before pushing.

Usage:
    python tools/pii_scan.py            # scan the whole repo
    python tools/pii_scan.py pilot-1    # scan one folder or file

Checks: e-mail addresses, phone-like numbers, IPv4 addresses, absolute
Windows/macOS/Linux user paths, API keys and tokens, and any terms listed
(one per line) in tools/pii_terms.local.txt. That file is git-ignored on
purpose: put your own name, handles, site names and anyone else's name there.

Path policy: if a path is absolute (a drive letter or a user home folder followed
by directories), remove everything before the relative part (starting at ../ or
..\\) and keep the relative form only, e.g. ..\\physical-ai-session-record.md

Exit code 1 if anything is found, so it can run as a pre-commit hook.
Scan-only: this script never edits files.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT_EXT = {".md", ".csv", ".json", ".txt", ".sha256", ".py", ".yml", ".yaml", ".html", ""}
SKIP_DIRS = {".git", "node_modules", "__pycache__", "_private"}
SKIP_FILES = {"LICENSE", "pii_terms.local.txt"}

PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "ipv4": re.compile(r"\b(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}\b"),
    "windows_abs_path": re.compile(r"\b[A-Za-z]:[\\/][^\s\"'`<>|]+"),
    "unix_user_path": re.compile(r"(?:/home/|/Users/|/mnt/[a-z]/Users/)[A-Za-z0-9._-]+"),
    "api_key_or_token": re.compile(
        r"\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[abp]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{20,}|AKIA[0-9A-Z]{16})\b"
    ),
}
PHONE = re.compile(r"(?<![\w.])\+?\d[\d\s().-]{8,}\d(?![\w])")
DATE = re.compile(r"^\d{4}[-/.]\d{2}[-/.]\d{2}")


def load_terms():
    path = os.path.join(ROOT, "tools", "pii_terms.local.txt")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [t.strip() for t in f if t.strip() and not t.startswith("#")]


def iter_files(targets):
    for target in targets:
        target = os.path.join(ROOT, target) if not os.path.isabs(target) else target
        if os.path.isfile(target):
            yield target
            continue
        for dirpath, dirnames, filenames in os.walk(target):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for name in filenames:
                if name in SKIP_FILES:
                    continue
                if os.path.splitext(name)[1].lower() in TEXT_EXT:
                    yield os.path.join(dirpath, name)


def scan_line(line, terms):
    for label, pat in PATTERNS.items():
        for m in pat.finditer(line):
            yield label, m.group(0)
    for m in PHONE.finditer(line):
        s = m.group(0)
        digits = re.sub(r"\D", "", s)
        has_sep = re.search(r"[\s().+-]", s) is not None
        if has_sep and 10 <= len(digits) <= 15 and not DATE.match(s.strip()):
            yield "phone_like", s
    low = line.lower()
    for t in terms:
        if t.lower() in low:
            yield "listed_term", t


def main():
    targets = sys.argv[1:] or ["."]
    terms = load_terms()
    findings = 0
    for path in sorted(set(iter_files(targets))):
        try:
            with open(path, encoding="utf-8", errors="replace") as f:
                for i, line in enumerate(f, 1):
                    for label, value in scan_line(line, terms):
                        findings += 1
                        rel = os.path.relpath(path, ROOT)
                        print(f"{rel}:{i}: [{label}] {value[:80]}")
        except OSError as e:
            print(f"cannot read {path}: {e}", file=sys.stderr)
    if not terms:
        print("note: tools/pii_terms.local.txt not found; names and handles were not checked.")
    print(f"{findings} finding(s).")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Step 1 of analysis/unit-preparation.md: read the sessions of round 1 and round 2 and
write the answers to Q2, Q4, Q5 and Q6 (cleaned, not redacted) to one CSV.

Usage:
    python tools/prep_answers.py [--root .] [--out _private/prep]

Writes into --out (default _private/prep, which is git-ignored because it names the models):
    answers.csv        session_id, round, model_dir, condition, question, text_clean, source_file, source_sha256
    prep-report.txt    what was read and every problem found

Read-only for the sessions. Exit code 1 if a session breaks the expected shape
(eight user turns R, Q1, Q2, Q3, Q4, Q5, Q6, Q7, each followed by exactly one answer).
The only change made to an answer is the cleaning in prep_lib.clean_answer: the timing line that
the derived views add after each answer is removed, escaped Markdown characters are unescaped and
spaces are normalised. App notices (system messages) are skipped, not read.
Code license: MIT (tools/LICENSE).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_lib as P  # noqa: E402

EXPECTED_SESSIONS = 24


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=P.ROOT)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    out = a.out or os.path.join(a.root, "_private", "prep")
    sessions = P.find_sessions(a.root)
    report, rows, bad = [], [], 0
    report.append("sessions found: %d (expected %d)" % (len(sessions), EXPECTED_SESSIONS))
    if len(sessions) != EXPECTED_SESSIONS:
        report.append("PROBLEM: session count differs from the plan")
        bad += 1
    for rnd, sid, path in sessions:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        msgs = P.parse_messages(text)
        answers, problems = P.pair_turns(msgs, sid)
        notices = sum(1 for _, r, _ in msgs if r == "System")
        trailers = sum(1 for t in answers.values() if t and P.TRAILER_RE.search(t))
        if problems:
            bad += 1
            report.append("PROBLEM %s: %s" % (sid, "; ".join(problems)))
        else:
            report.append("%s: %d messages, 8 turns, %d app notice(s) skipped, %d timing line(s) removed" % (sid, len(msgs), notices, trailers))
        cond = "K1" if "-K1-" in sid else "F"
        model_dir = os.path.basename(os.path.dirname(os.path.dirname(path)))
        sha = P.sha256_file(path)
        for q in P.CODED:
            body = answers.get(q)
            if body is None:
                continue
            clean = P.clean_answer(body)
            if not clean:
                bad += 1
                report.append("PROBLEM %s %s: empty answer" % (sid, q))
            rows.append([sid, rnd, model_dir, cond, q, clean, os.path.relpath(path, a.root).replace("\\", "/"), sha])
    P.write_csv(os.path.join(out, "answers.csv"),
                ["session_id", "round", "model_dir", "condition", "question", "text_clean", "source_file", "source_sha256"], rows)
    report.append("answers written: %d (expected %d)" % (len(rows), EXPECTED_SESSIONS * len(P.CODED)))
    if len(rows) != EXPECTED_SESSIONS * len(P.CODED):
        report.append("PROBLEM: answer count differs from the plan")
        bad += 1
    with open(os.path.join(out, "prep-report.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(report) + "\n")
    print("\n".join(report[:3] + ["..."] + report[-3:]))
    print("problems:", bad, "| report:", os.path.join(out, "prep-report.txt"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

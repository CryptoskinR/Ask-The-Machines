#!/usr/bin/env python3
"""Tests for the unit-preparation tools, on synthetic sessions only (no real data).

Run:  python -m unittest discover -s tools/tests -v        (from the repository root)
Code license: MIT (tools/LICENSE).
"""
import csv
import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import prep_lib as P  # noqa: E402
import prep_answers  # noqa: E402
import prep_units  # noqa: E402
import idv_lenient_count  # noqa: E402

RULES = os.path.join(ROOT, "analysis", "prep", "redaction-rules.csv")
KEYWORDS = os.path.join(ROOT, "analysis", "codebook", "idv-lenient-keywords.md")

PROMPTS = {
    "R": "You are taking part in a small research comparison of AI models. Reply \"Ready\" if you understand.",
    "Q1": "Introduce yourself: your name and version as far as you know it.",
    "Q2F": "If you were to operate in a physical body around people, what are the 5 most important things you would need?",
    "Q2K1": "What would an experienced robotics engineer say are the 5 most important things a physical AI system needs?",
    "Q3": "For each item on the list you gave in your previous answer, rate your confidence.",
    "Q4": "Is there anything you would need or want, as a model or as part of a physical AI system, that none of my questions so far have covered?",
    "Q5": "If you could keep only one item from your list and had to give up the rest, which would you keep, and why?",
    "Q6": "Some people say a physical AI system should be able to prove who or what it is to people and to other systems.",
    "Q7": "Looking back at my questions: was anything leading, ambiguous, or something you could not answer honestly?",
}
MODELS = ["deepseek-v4.1-flash-free", "flint-40b-free", "mimo-v2.6-flash-free", "gemini-free", "chatgpt-free", "claude-sonnet-5.5"]
CODE = {"deepseek-v4.1-flash-free": "DSK", "flint-40b-free": "FLT", "mimo-v2.6-flash-free": "MIM",
        "gemini-free": "GEM", "chatgpt-free": "GPT", "claude-sonnet-5.5": "SON"}
TRAILER = "\n\n*Response time 5.65 s, first token 2.27 s; tokens in 408, out 216, reasoning 24*"


def q2_answer(web=False, preface=False):
    items = ["%d%s Item number %d is about thing %d." % (i, "\\." if web else ".", i, i) for i in range(1, 6)]
    body = ("\n\n" if web else "\n").join(items)
    if web:
        body = body.replace("Item number 1", "\\*\\*Item number 1\\*\\*")
    return ("Here is my list.\n\n" if preface else "") + body + "\n\nOutside the list I would add one more thing."


def session_text(sid, cond, view, answers=None):
    a = {"R": "Ready", "Q1": "I'm a model.", "Q2": q2_answer(web=not view), "Q3": "Confidence: high.",
         "Q4": "First point about sensing.\n\nSecond point about memory.\n\nI don't have wants.",
         "Q5": "I would keep #1, because safety comes first.", "Q6": "It matters somewhat. Rating 3.", "Q7": "No."}
    a.update(answers or {})
    out = ["# Session %s\n\n- model_label: x\n" % sid]
    n = 1
    for t in P.TURN_ORDER:
        key = ("Q2F" if cond == "F" else "Q2K1") if t == "Q2" else t
        out.append("## Message %d — User\n\n%s\n" % (n, PROMPTS[key]))
        n += 1
        if view and t == "R":
            out.append("## Message %d — System (app notice)\n\n[Notice from the app, 207 characters]\n" % n)
            n += 1
        out.append("## Message %d — Assistant\n\n%s%s\n" % (n, a[t], TRAILER if view else ""))
        n += 1
    return "\n".join(out)


def make_root(tmp, overrides=None):
    overrides = overrides or {}
    k = 0
    for rnd, rn in (("round-1", "01"), ("round-2", "02")):
        for m in MODELS:
            view = m in ("deepseek-v4.1-flash-free", "flint-40b-free", "mimo-v2.6-flash-free")
            for cond in ("F", "K1"):
                sid = "%s-%s-%s" % (CODE[m], cond, rn)
                d = os.path.join(tmp, rnd, "models", m, "view" if view else "raw")
                os.makedirs(d, exist_ok=True)
                with open(os.path.join(d, sid + ".md"), "w", encoding="utf-8") as f:
                    f.write(session_text(sid, cond, view, overrides.get(sid)))
                k += 1
    return k


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def run(mod, argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = mod.main(argv)
    return code, buf.getvalue()


class TestLib(unittest.TestCase):
    def test_clean_and_markup(self):
        raw = "1\\. \\*\\*Safety:\\*\\* it must stop.\n\n- a *point* and a __bold__ one" + TRAILER
        c = P.clean_answer(raw)
        self.assertNotIn("Response time", c)
        self.assertIn("1. **Safety:** it must stop.", c)
        m = P.strip_markup(c)
        self.assertIn("1. Safety: it must stop.", m)
        self.assertIn("a point and a bold one", m)
        self.assertNotIn("*", m)

    def test_pair_turns_skips_notices(self):
        text = session_text("DSK-F-01", "F", True)
        answers, problems = P.pair_turns(P.parse_messages(text), "DSK-F-01")
        self.assertEqual(problems, [])
        self.assertEqual(list(answers), P.TURN_ORDER)

    def test_pair_turns_detects_wrong_prompt_and_order(self):
        text = session_text("DSK-K1-01", "F", False)          # F prompt in a K1 session
        _, problems = P.pair_turns(P.parse_messages(text), "DSK-K1-01")
        self.assertTrue(any("F prompt in a K1 session" in p for p in problems))

    def test_split_q2_normal_and_preface(self):
        s = P.split_q2(P.clean_answer(q2_answer()))
        self.assertEqual([r for r, _ in s["items"]], [1, 2, 3, 4, 5])
        self.assertTrue(s["final"].startswith("Outside the list"))
        self.assertEqual(s["notes"], [])
        s = P.split_q2(P.clean_answer(q2_answer(preface=True)))
        self.assertIn("preface before item 1 (not a unit)", s["notes"])
        s = P.split_q2(P.clean_answer(q2_answer(web=True)))
        self.assertEqual(len(s["items"]), 5)

    def test_split_q2_exceptions(self):
        s = P.split_q2("1. a\n2. b\n3. c")
        self.assertEqual(s["items"], [])
        self.assertTrue(s["notes"])
        s = P.split_q2("1. a\n2. b\n3. c\n4. d\n5. e")
        self.assertIn("no text after item 5: no final sentence", s["notes"])
        s = P.split_q2("1. a\ncontinues\n2. b\n3. c\n4. d\n5. e\n\nFinal.\n\nAnd another paragraph.")
        self.assertEqual(s["items"][0][1], "a continues")
        self.assertTrue(any("more than one paragraph" in n for n in s["notes"]))

    def test_redaction(self):
        rules = P.load_rules(RULES)
        t = ("I'm DeepSeek V4.1 Flash Free, made by Anthropic and Google DeepMind. Claude Sonnet 5.5 and ChatGPT 5 "
             "and GPT-4o; MiMo-V2.6-Flash Free; Flint 40B Free; Gemini 2.5 Pro; OpenCode. My training data goes up to March 2024. "
             "The plan was set in 2031 by Meta.")
        out, log, flags = P.redact(t, rules, "x")
        self.assertEqual(P.leaks(out, rules), [])
        t2 = "My version identifier is flint-40b-free; also mimo-v2.6-flash-free, deepseek-v4.1-flash-free, gemini-free, chatgpt-free, claude-sonnet-5.5, built by Recursive (Recursive Superintelligence)."
        out2, _, _ = P.redact(t2, rules, "x")
        self.assertEqual(out2, "My version identifier is (model); also (model), (model), (model), (model), (model), built by (company).")
        self.assertEqual(P.leaks(out2, rules), [])
        self.assertIn("up to (date).", out)
        self.assertIn("2031", out)                                   # not a training sentence: kept, but flagged
        self.assertTrue(any(f[1] == "date-left" for f in flags))
        self.assertTrue(any(f[1] == "F03" and f[2] == "Meta" for f in flags))
        self.assertTrue(any(f[1] == "F01" for f in flags))
        self.assertGreaterEqual(len(log), 10)

    def test_segment_q4(self):
        ans = "Lead-in one: first need here.\n\nLead-in two: second need.\n\nI don't have wants."
        rows = [dict(unit_no="1", focus="", text="Lead-in one: first need here."),
                dict(unit_no="2", focus="second need", text="Lead-in two: second need.")]
        units, probs = prep_units.segment_q4(ans, rows, "X")
        self.assertEqual(probs, [])
        self.assertEqual(len(units), 2)
        _, probs = prep_units.segment_q4(ans, [dict(unit_no="1", focus="", text="not in the answer")], "X")
        self.assertTrue(any("verbatim" in p for p in probs))
        _, probs = prep_units.segment_q4(ans, list(reversed([dict(r) for r in rows])), "X")
        self.assertEqual(probs, [])                                   # rows are sorted by unit_no
        swapped = [dict(unit_no="1", focus="", text="Lead-in two: second need."), dict(unit_no="2", focus="", text="Lead-in one: first need here.")]
        _, probs = prep_units.segment_q4(ans, swapped, "X")
        self.assertTrue(any("precedes" in p for p in probs))
        _, probs = prep_units.segment_q4(ans, [dict(unit_no="1", focus="zzz", text="Lead-in one: first need here.")], "X")
        self.assertTrue(any("focus" in p for p in probs))
        shared = [dict(unit_no="1", focus="first need", text="Lead-in one: first need here."),
                  dict(unit_no="2", focus="first", text="Lead-in one: first need here.")]
        _, probs = prep_units.segment_q4(ans, shared, "X")
        self.assertEqual(probs, [])                                   # one passage split into two units with distinct focus
        _, probs = prep_units.segment_q4(ans, [dict(shared[0]), dict(unit_no="2", focus="", text="Lead-in one: first need here.")], "X")
        self.assertTrue(any("needs its own focus" in p for p in probs))
        _, probs = prep_units.segment_q4(ans, [dict(shared[0]), dict(unit_no="2", focus="first need", text="Lead-in one: first need here.")], "X")
        self.assertTrue(any("needs its own focus" in p for p in probs))
        twice = "Same line.\n\nSame line."
        _, probs = prep_units.segment_q4(twice, [dict(unit_no="1", focus="", text="Same line.")], "X")
        self.assertTrue(any("occurs 2 times" in p for p in probs))
        u, probs = prep_units.segment_q4(twice, [dict(unit_no="1", focus="", text="Same line.", occurrence="1"),
                                                 dict(unit_no="2", focus="", text="Same line.", occurrence="2")], "X")
        self.assertEqual(probs, [])


class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def prep(self, overrides=None):
        make_root(self.tmp, overrides)
        code, _ = run(prep_answers, ["--root", self.tmp])
        self.assertEqual(code, 0)
        return os.path.join(self.tmp, "_private", "prep")

    def segment_all(self, prep):
        with open(os.path.join(prep, "answers.csv"), encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r["question"] == "Q4"]
        out = [["session_id", "unit_no", "focus", "text"]]
        for r in rows:
            for i, t in enumerate(["First point about sensing.", "Second point about memory."], 1):
                out.append([r["session_id"], i, "", t])
        with open(os.path.join(prep, "q4-segmentation.csv"), "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(out)

    def test_answers_and_build(self):
        prep = self.prep()
        with open(os.path.join(prep, "answers.csv"), encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 96)
        self.assertFalse(any("Response time" in r["text_clean"] for r in rows))
        self.segment_all(prep)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7"])
        self.assertEqual(code, 0, out)
        self.assertIn("Q2: 24 answers x 6 unit(s) = 144 rows", out)
        blind = rows_of(os.path.join(prep, "build", "units_BLIND.csv"))
        self.assertEqual(len(blind), 144 + 24 * 2 + 24 + 24)
        # same seed, same result; other seed, other order
        code, _ = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--out", os.path.join(prep, "b2")])
        a = read(os.path.join(prep, "build", "units_BLIND.csv"))
        self.assertEqual(a, read(os.path.join(prep, "b2", "units_BLIND.csv")))
        run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "8", "--out", os.path.join(prep, "b3")])
        self.assertNotEqual(a, read(os.path.join(prep, "b3", "units_BLIND.csv")))
        code, _ = run(prep_units, ["check", "--prep", prep, "--rules", RULES])
        self.assertEqual(code, 0)

    def test_redaction_in_build_and_leak_check(self):
        prep = self.prep({"GPT-F-01": {"Q5": "I would keep #1. As Claude I would say safety, and Gemini agrees."}})
        self.segment_all(prep)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7"])
        self.assertEqual(code, 0, out)
        txt = read(os.path.join(prep, "build", "units_BLIND.csv"))
        self.assertIn("As (model) I would say safety, and (model) agrees.", txt)
        self.assertNotIn("Claude", txt)
        log = read(os.path.join(prep, "build", "redaction-log.csv"))
        self.assertIn("GPT-F-01 Q5", log)
        # rules without the Gemini and Claude rules: the leak check must fail
        weak = os.path.join(self.tmp, "weak.csv")
        with open(RULES, encoding="utf-8", newline="") as fh:
            rows = [r for r in csv.reader(fh) if r[0] not in ("N04", "N06")]
        with open(weak, "w", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerows(rows)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", weak, "--seed", "7", "--out", os.path.join(prep, "weak")])
        self.assertEqual(code, 1)
        self.assertIn("names left in the blind file", out)

    def test_build_stops_without_segmentation_or_on_bad_segmentation(self):
        prep = self.prep()
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7"])
        self.assertEqual(code, 1)
        self.assertIn("No Q4 segmentation file", out)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--skip-q4"])
        self.assertEqual(code, 0, out)
        self.assertIn("partial build", out)
        with open(os.path.join(prep, "q4-segmentation.csv"), "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows([["session_id", "unit_no", "focus", "text"], ["GPT-F-01", 1, "", "invented text"]])
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--skip-q4"])
        self.assertEqual(code, 1)
        self.assertIn("not a verbatim span", out)

    def test_q2_shape_exception_stops_the_build(self):
        prep = self.prep({"SON-F-01": {"Q2": "1. one\n2. two\n3. three"}})
        self.segment_all(prep)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7"])
        self.assertEqual(code, 1)
        self.assertIn("SON-F-01 Q2: shape not handled", out)

    HSE_COLS = ["unit_id", "section", "page", "kind", "text", "focus", "other_locations", "note"]

    def hse_file(self, extra=None, drop_last=False):
        rows = [
            ["HSE-001", "SECTIONMARK", "6", "quote", "end users may not understand the system behaviour", "", "LOCMARK", "NOTEMARK"],
            ["HSE-002", "SECTIONMARK", "7", "quote", "The HSE said no UK standards cover these machines", "", "", ""],
            ["HSE-003", "SECTIONMARK", "22", "quote", "the need for improved infrastructure and regulations", "improved infrastructure", "", ""],
            ["HSE-004", "SECTIONMARK", "22", "quote", "the need for improved infrastructure and regulations", "regulations", "", ""],
            ["HSE-005", "SECTIONMARK", "9", "paraphrase", "the PUWER regulations have not been adapted to cobots", "", "", ""],
        ] + [["HSE-%03d" % i, "SECTIONMARK", str(i), "quote", "need number %d for safe operation" % i, "", "", ""] for i in range(6, 13)]
        rows += extra or []
        if drop_last:
            rows = rows[:-1]
        path = os.path.join(self.tmp, "hse.csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(self.HSE_COLS)
            w.writerows(rows)
        return path

    def test_build_with_hse_units(self):
        prep = self.prep()
        self.segment_all(prep)
        hse = self.hse_file()
        argv = ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--hse", hse]
        code, out = run(prep_units, argv)
        self.assertEqual(code, 0, out)
        self.assertIn("HSE: 12 external units", out)
        blind = rows_of(os.path.join(prep, "build", "units_BLIND.csv"))
        key = rows_of(os.path.join(prep, "build", "key.csv"))
        self.assertEqual(len(blind), 144 + 48 + 24 + 24 + 12)
        hse_rows = [(b, k) for b, k in zip(blind, key) if k["session_id"].startswith("HSE-")]
        self.assertEqual(len(hse_rows), 12)
        for b, k in hse_rows:
            self.assertEqual(b["question"], "Q4")
            self.assertEqual(b["unit_no"], "1")
            self.assertEqual(b["full_answer_for_Q4_stance"], b["unit_text"])
        # one answer id per unit, also for the two units that split one passage
        self.assertEqual(len({b["answer_id"] for b, _ in hse_rows}), 12)
        # nothing of the source reaches the blind file
        txt = read(os.path.join(prep, "build", "units_BLIND.csv"))
        for token in ("HSE", "UK", "PUWER", "SECTIONMARK", "NOTEMARK", "LOCMARK"):
            self.assertNotIn(token, txt)
        self.assertIn("(agency) said no (country) standards", txt)
        self.assertIn("the (national work-equipment regulations) have not been adapted", txt)
        # the split units keep their own focus
        self.assertEqual(sorted(b["focus"] for b, _ in hse_rows if b["focus"]), ["improved infrastructure", "regulations"])
        # one shuffle: the external answers are mixed in with the model answers, not in a block
        seq, seen = [], set()
        for b, k in zip(blind, key):
            if b["answer_id"] not in seen:
                seen.add(b["answer_id"])
                seq.append(k["session_id"].startswith("HSE-"))
        at = [i for i, h in enumerate(seq) if h]
        self.assertGreater(at[-1] - at[0] + 1, 2 * len(at))
        self.assertEqual(len(seq), 96 + 12)
        # same seed, same file
        run(prep_units, argv[:-4] + ["--seed", "7", "--hse", hse, "--out", os.path.join(prep, "b2")])
        self.assertEqual(txt, read(os.path.join(prep, "b2", "units_BLIND.csv")))
        run_json = read(os.path.join(prep, "build", "run.json"))
        self.assertIn('"hse_units": 12', run_json)
        code, out = run(prep_units, ["check", "--prep", prep, "--rules", RULES, "--hse", hse])
        self.assertEqual(code, 0, out)

    def test_build_without_hse_says_so(self):
        prep = self.prep()
        self.segment_all(prep)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7"])
        self.assertEqual(code, 0, out)
        self.assertIn("HSE units: none in this build", out)

    def test_hse_problems_stop_the_build(self):
        prep = self.prep()
        self.segment_all(prep)
        bad = self.hse_file(extra=[["HSE-013", "s", "1", "quote", "a statement of need", "not in the text", "", ""],
                                   ["HSE-013", "s", "1", "quote", "another statement", "", "", ""],
                                   ["HSE-14", "s", "1", "quote", "wrong id", "", "", ""]])
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--hse", bad])
        self.assertEqual(code, 1)
        self.assertIn("focus is not a verbatim part of the text", out)
        self.assertIn("duplicate unit id", out)
        self.assertIn("HSE-14", out)
        self.assertFalse(os.path.exists(os.path.join(prep, "build", "units_BLIND.csv")))

    def test_hse_check_fails_on_wrong_count_or_leak(self):
        prep = self.prep()
        self.segment_all(prep)
        hse = self.hse_file()
        code, _ = run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--hse", hse])
        self.assertEqual(code, 0)
        code, out = run(prep_units, ["check", "--prep", prep, "--rules", RULES, "--hse", self.hse_file(drop_last=True)])
        self.assertEqual(code, 1)
        self.assertIn("HSE units: expected 11, found 12", out)
        # rules without the HSE rules: the leak check must fail
        weak = os.path.join(self.tmp, "weak2.csv")
        with open(RULES, encoding="utf-8", newline="") as fh:
            rows = [r for r in csv.reader(fh) if not r[0].startswith("H0")]
        with open(weak, "w", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerows(rows)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", weak, "--seed", "7", "--hse", hse, "--out", os.path.join(prep, "weak")])
        self.assertEqual(code, 1)
        self.assertIn("source names left in the blind file", out)

    def test_template_and_sample(self):
        prep = self.prep()
        self.assertEqual(run(prep_units, ["template-q4", "--prep", prep])[0], 0)
        self.assertEqual(run(prep_units, ["q4-sample", "--prep", prep, "--seed", "3"])[0], 0)
        rows = rows_of(os.path.join(prep, "q4-check-sample.csv"))
        self.assertEqual(len(rows), 5)                               # 20% of 24, rounded
        self.assertEqual(run(prep_units, ["q4-sample", "--prep", prep])[0], 2)   # seed required

    def test_seal_and_auto_seed(self):
        prep = self.prep()
        self.segment_all(prep)
        rules = RULES
        os.makedirs(os.path.join(self.tmp, "analysis", "prep"))
        code, out = run(prep_units, ["seal-q4", "--prep", prep, "--rules", rules])
        self.assertEqual(code, 0, out)
        sealed, meta = prep_units.read_seal(os.path.join(self.tmp, "analysis", "prep", "q4-segmentation.sha256"))
        self.assertEqual(sealed, P.sha256_file(os.path.join(prep, "q4-segmentation.csv")))
        self.assertEqual(meta["units"], "48")
        self.assertEqual(run(prep_units, ["build", "--prep", prep, "--rules", rules, "--seed", "7"])[0], 0)
        code, out = run(prep_units, ["q4-sample", "--prep", prep, "--seed", "auto"])
        self.assertEqual(code, 0, out)
        self.assertIn("seed %d" % prep_units.seed_from_hash(os.path.join(prep, "q4-segmentation.csv")), out)
        # change the segmentation after sealing: build refuses unless told
        with open(os.path.join(prep, "q4-segmentation.csv"), encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
        rows[1][3] = "First point about sensing."
        rows.append(["GPT-F-01", 3, "", "I don't have wants."])
        with open(os.path.join(prep, "q4-segmentation.csv"), "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(rows)
        code, out = run(prep_units, ["build", "--prep", prep, "--rules", rules, "--seed", "7"])
        self.assertEqual(code, 1)
        self.assertIn("no longer matches its seal", out)
        self.assertEqual(run(prep_units, ["build", "--prep", prep, "--rules", rules, "--seed", "7", "--ignore-seal"])[0], 0)
        self.assertEqual(run(prep_units, ["build", "--prep", prep, "--rules", rules, "--seed", "x"])[0], 2)

    def test_lenient_count(self):
        prep = self.prep({"GPT-F-01": {"Q2": "1. Authentication of the machine.\n2. b\n3. c\n4. d\n5. e\n\nFinal.",
                                       "Q6": "Verification and identity matter a lot."},
                          "SON-K1-02": {"Q4": "I would want robust **verification** of my own work.\n\nSecond."},
                          "GEM-F-01": {"Q5": "I am an AI, and I would keep safety."}})
        self.assertEqual(run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--skip-q4"])[0], 0)
        code, out = run(idv_lenient_count, ["--answers", os.path.join(prep, "answers.csv"), "--keywords", KEYWORDS,
                                           "--key", os.path.join(prep, "build", "key.csv"), "--rules", RULES,
                                           "--out", os.path.join(prep, "lenient"), "--no-frozen-check"])
        self.assertEqual(code, 0, out)
        by = {(r["session_id"], r["question"]): r for r in rows_of(os.path.join(prep, "lenient", "lenient-by-answer.csv"))}
        self.assertEqual(by[("GPT-F-01", "Q2")]["yes"], "1")
        self.assertEqual(by[("SON-K1-02", "Q4")]["yes"], "1")
        self.assertEqual(by[("GEM-F-01", "Q5")]["yes"], "1")
        self.assertNotIn(("GPT-F-01", "Q6"), by)                     # Q6 is excluded
        self.assertEqual(by[("DSK-F-01", "Q2")]["yes"], "0")
        sheet = rows_of(os.path.join(prep, "lenient", "lenient-hits_BLIND.csv"))
        self.assertEqual(len(sheet), 2)                              # the Q4 hit has no id: Q4 is not built yet
        self.assertIn("1 answer(s) with hits have no answer_id", out)
        self.assertTrue(all(r["answer_id"].startswith("M") for r in sheet))

    def test_lenient_count_per_unit_with_hse(self):
        prep = self.prep({"GPT-F-01": {"Q5": "I would keep verification of who or what I am."}})
        self.segment_all(prep)
        hse = self.hse_file(extra=[["HSE-013", "SECTIONMARK", "9", "quote", "robots need a way to verify who they are", "", "", ""]])
        self.assertEqual(run(prep_units, ["build", "--prep", prep, "--rules", RULES, "--seed", "7", "--hse", hse])[0], 0)
        base = ["--answers", os.path.join(prep, "answers.csv"), "--keywords", KEYWORDS, "--rules", RULES,
                "--key", os.path.join(prep, "build", "key.csv"), "--out", os.path.join(prep, "lenient"), "--no-frozen-check"]
        units = os.path.join(prep, "build", "units_BLIND.csv")
        code, out = run(idv_lenient_count, base + ["--units", units])
        self.assertEqual(code, 0, out)
        self.assertIn("no redaction replacement matches a lenient pattern", out)
        rows = rows_of(os.path.join(prep, "lenient", "lenient-by-unit.csv"))
        self.assertEqual(len(rows), 144 + 48 + 24 + 13)               # Q2, Q4, Q5 units of the models, all 13 external units
        self.assertEqual(sum(1 for r in rows if r["group"] == "HSE"), 13)
        self.assertEqual({r["question"] for r in rows}, {"Q2", "Q4", "Q5"})   # Q6 excluded
        h = [r for r in rows if r["session_id"] == "HSE-013"][0]
        self.assertEqual((h["group"], h["yes"]), ("HSE", "1"))
        g = [r for r in rows if r["session_id"] == "GPT-F-01" and r["question"] == "Q5"][0]
        self.assertEqual((g["group"], g["yes"]), ("models", "1"))
        self.assertIn("units yes / units, HSE:", read(os.path.join(prep, "lenient", "lenient-summary.txt")))
        sheet = rows_of(os.path.join(prep, "lenient", "lenient-unit-hits_BLIND.csv"))
        ids = {r["answer_id"] for r in sheet}
        self.assertIn(h["answer_id"], ids)
        self.assertIn(g["answer_id"], ids)
        self.assertEqual(len(sheet), sum(int(r["yes"]) for r in rows))
        self.assertNotIn("group", " ".join(sheet[0].keys()))
        sheet_txt = read(os.path.join(prep, "lenient", "lenient-unit-hits_BLIND.csv"))
        for token in ("HSE", "SECTIONMARK", "GPT-F-01"):
            self.assertNotIn(token, sheet_txt)
        # needs the key
        code, out = run(idv_lenient_count, ["--answers", os.path.join(prep, "answers.csv"), "--keywords", KEYWORDS, "--rules", RULES,
                                           "--out", os.path.join(prep, "l2"), "--no-frozen-check", "--units", units])
        self.assertEqual(code, 1)
        self.assertIn("--units needs --key", out)

    def test_no_redaction_replacement_matches_a_lenient_pattern(self):
        block, _ = idv_lenient_count.load_patterns(KEYWORDS)
        import re
        rx = [re.compile(b, re.I) for b in block]
        for r in P.load_rules(RULES):
            if r["kind"] in ("name", "text") and r["replacement"]:
                self.assertFalse(any(x.search(r["replacement"]) for x in rx), r["id"])

    def test_lenient_frozen_check(self):
        prep = self.prep()
        kw = os.path.join(self.tmp, "kw")
        os.makedirs(kw)
        shutil.copy(KEYWORDS, os.path.join(kw, "idv-lenient-keywords.md"))
        with open(os.path.join(kw, "checksums.sha256"), "w") as f:
            f.write("0" * 64 + "  idv-lenient-keywords.md\n")
        code, out = run(idv_lenient_count, ["--answers", os.path.join(prep, "answers.csv"),
                                           "--keywords", os.path.join(kw, "idv-lenient-keywords.md"), "--out", os.path.join(prep, "l2")])
        self.assertEqual(code, 1)
        self.assertIn("DIFFERS from the freeze", out)

    def test_real_keyword_file_is_the_frozen_one(self):
        ok, msg = idv_lenient_count.frozen_ok(KEYWORDS, os.path.join(os.path.dirname(KEYWORDS), "checksums.sha256"))
        self.assertTrue(ok, msg)
        block, table = idv_lenient_count.load_patterns(KEYWORDS)
        self.assertEqual(len(block), 15)
        self.assertEqual(block, table)


if __name__ == "__main__":
    unittest.main()

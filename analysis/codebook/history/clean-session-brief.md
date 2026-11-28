# READ FIRST — task: build codebook v1 for the "Ask the Machines" study

You are a fresh session. The person uploading this zip has told you only to read this file first and then build the codebook. Chat with them in the language they write in (they usually write Persian); write all files in English.

## 0. Ground rules (important for study validity)

1. **You have not seen the main data, and you must not.** The study has two main rounds (round-1, round-2). They are NOT in this zip. If the person pastes or uploads anything from them, stop and say that it would contaminate the codebook. Build the codebook **only** from the pilot data in this zip.
2. If you have any memory, project notes or earlier-chat knowledge about this study, its results, or its authors' hypotheses, say so in your first reply (one or two lines) and list it. Do not use it to shape categories.
3. Do not browse the web. Do not add outside sources. Do not run any lookup for this task.
4. You are building a **measurement instrument**, not testing a hypothesis. Apply the same strictness to every category. Do not make a category easy to fill because someone hopes to find it, and do not make another hard to fill because someone doubts it.
5. Do not invent findings. Anything you notice in the pilot is a hypothesis (n = 1 per cell). Report it only as a codebook design note.

## 1. Study in brief

- Several AI models (chat models, free tiers) were each asked the same fixed sequence of questions in a fresh chat about what "Physical AI" (AI that senses, decides and acts in the physical world through a body or device) needs to work safely around people.
- The framing of the study is: **what do models say when asked, and how does this compare with industry documents?** It is not a claim about what models "need". Model self-reports are weak evidence, and the models were prompted by the researcher's wording.
- Exact prompts are in `protocol-v2.md` (blocks Q1 to Q7). Q2 has several framings: N (neutral), F (first person), C (contrarian skeptic), K1 (control: "what would an experienced robotics engineer say"). **The main study uses only F and K1.** The pilot contains N, F and C only. Your categories must also work for K1-style answers, which are third-person engineering lists. Q3 asks for confidence and source type, Q4 is open ("anything you'd need or want that my questions did not cover"), Q5 is "keep only one item from your list", Q6 asks how important it is that a physical AI can prove who or what it is (with an optional 1 to 5 rating), Q7 is a meta question.
- Q6 is deliberately last and deliberately worded with "Some people say …" so that **spontaneous mention** of identity or verification in Q2 and Q4 can be compared with **prompted** response in Q6. Because of this, the codebook must be able to tell clearly whether an item in Q2/Q4/Q5 is about identity/verification or not.
- Later steps (not your job now): the codebook is frozen and committed, then three coders (author sample, Claude, and a model from a company that was not a respondent) code anonymised, shuffled answers blind, agreement is computed (Cohen's kappa), and results are compared with 3 to 5 external industry documents using the same codebook.

## 2. What is in this zip

- `protocol-v2.md` — exact prompts.
- `pilot_by_question/Q2…Q7_answers.md` — all pilot answers grouped by question (best way to read).
- `pilot_sessions/<ID>.md` — the same answers per session. Session ID = `<MODEL>-<FRAMING>-<REP>`; DSK = DeepSeek, FLT = Flint, GEM = Gemini, MIM = MiMo. `P1x` = extra pilot repeat.
- `templates/` — output templates (section 5).

Pilot data caveats (record them in your notes, they matter for design): 12 sessions, one replicate each, from 4 models; Gemini sessions are only the models' own re-typed exports (not verbatim records), except `GEM-F-P1x` which is a copied chat; the pilot environment differed from the main rounds; main rounds have 6 models and 24 sessions (F and K1 only). The post-session export step and any app notices were removed from the files here.

## 3. What to build (deliverable 1: `codebook-v1.md`)

A codebook with **8 to 12 categories** (the author's pre-planned seed list is below; you may merge, split or rename based on the pilot, but explain every change in the issues file). Seed list, in the author's words and not as a finding:
hardware and sensing; energy and power; data and simulation; compute and latency; safety and reliability; identity and trust; regulation and liability; human oversight; self-oriented needs (memory, continuity); other.

For **each category** give:
- ID (short code), name, one-sentence definition;
- inclusion examples (quote ≤ 25 words from the pilot, with session ID and question) and exclusion examples (near misses, with the category they belong to instead);
- the nearest confusable categories and the rule that separates them.

**Required design decisions** (write each as an explicit numbered rule):
1. **Units of analysis.** Q2: each ranked item (≤ 5) is one unit with its rank stored; the final "anything that doesn't fit" sentence is a separate unit. Q4: split into separate need-statements (one need per unit). Q5: the single kept item is one unit. Q6: separate scheme in section 4.
2. **One primary code per unit.** Single-label, so agreement can be computed. Define a tie-break order for units that mention two things (for example "perception with calibrated uncertainty"). Do not allow double coding. Provide a rule such as "code the head noun / the thing the system must HAVE, not the reason".
3. **Equal-treatment rule.** The same decision procedure applies to every category; no category gets looser matching. Also state how you prevent "identity" from being over-coded: an item counts as identity/verification only if it is about the system proving or having a verifiable who/what/which-system (authentication, attestation, provenance, disclosure that it is a machine, anti-spoofing, credentials). **Accountability, liability, audit logs, regulation, and "someone responsible" are a different category** (they may be adjacent; say exactly where the line is). Identity as persistence ("my identity or logs should survive maintenance") is not verification; say how to code it.
4. **Model-side vs system-side tag** (separate variable, per Q4 unit and optionally Q2): does the need belong to the *language model itself* (memory across chats, feedback from consequences, self-knowledge of limits, being updated) or to the *physical system* (sensors, actuators, power, e-stop)? Include "unclear".
5. **Stance on wanting (Q4 only, one value per answer):** (a) flat denial of wants or needs ("I don't have personal wants"), (b) hedged / uncertain, (c) speaks as if it wants or needs, no caveat, (d) answers only in functional terms with no stance. Give examples.
6. **"Other" cap.** Define a rule: if a unit can be placed in a real category, it must not go to "other". Report the proportion of "other" in your pilot test; if it exceeds 15%, revise.
7. **Ambiguity rule.** What a coder does with truncated, empty, off-topic, or instruction-violating answers (for example Q3 adding a new item), and with answers that restate the prompt.
8. **Coder independence.** The codebook must be usable by a coder who has not seen this study, who sees only an anonymised answer and the codebook. Avoid references to model names or to this document's context inside the category definitions.

## 4. Q5 and Q6 mini-schemes (inside the same codebook)

- **Q5:** category of the kept item (same categories as Q2), plus reason type from a small closed list you derive from the pilot (suggested shape: "works when everything else fails", "prerequisite for the rest", "irreversibility of harm", "other").
- **Q6:** extract the 1 to 5 rating exactly as written (if none, "no rating"; if a range or half point, record as written), then tag the justification themes you actually see (suggested themes to test: accountability or traceability, anti-spoofing or security, trust, privacy or surveillance caveat, "does not replace safety", varies by context). Also record whether the answer treats identity as **about the machine**, **about the humans giving instructions**, or both.

## 5. Other deliverables

2. `dev-coding-pilot.csv` — columns: `session_id, question, unit_no, rank_if_any, text_short, primary_code, model_vs_system_tag, stance_if_Q4, notes`. Code **all** pilot units in Q2, Q4, Q5 (Q6 per the mini-scheme). Use `templates/coding-sheet-template.csv` as the header.
3. `codebook-issues.md` — every unit that was hard to code, every boundary decision, every category you merged or split, the "other" rate, and a short list of questions for the author. Mark whether each issue should be resolved before freezing.
4. `coder-instructions.md` — a self-contained prompt (≤ 600 words) to give a blind coder (another LLM or a human) together with `codebook-v1.md` and a shuffled, anonymised file of answers; it must define the exact output format (CSV columns above), forbid guessing model identity, and require "uncodable" with a reason instead of forcing a category.
5. A final short summary in chat (in the person's language): what you built, the three hardest decisions, and what you want the author to decide.

Files go in the outputs folder and are presented to the person. Keep each file focused; do not create extra files.

## 6. After you finish (for the person, not for you)

Bring the files back to the original project chat. The codebook will be checked for clarity there only; categories will not be changed there. Then it is frozen (committed to the repo as `analysis/codebook-v1.md` with a tag) before any main data is coded.

# Pilot 0 — Anomalies Log

Status: **closed** (pilot 0 is archived as protocol-development data and is **not** pooled into the main analysis).
Scope: three single-chat sessions run through OpenCode — DeepSeek V4.1 Flash Free (`DSK-P0-ALL`), Flint 40B Free (`FLT-P0-ALL`), Grok 4.7 (`GRK-P0-ALL`, excluded).
Raw files are stored unchanged under `models/*/raw/` and `excluded/*/raw/`; integrity hashes are in `checksums.sha256`.

Severity: **High** = invalidates a planned comparison; **Medium** = weakens a comparison or measurement; **Low** = recorded for transparency.

## Summary

| ID | Area | Severity | Affects | Fixed in protocol v2? |
|----|------|----------|---------|-----------------------|
| A-01 | Session design | High | all | Yes |
| A-02 | Q5 template | High | all | Yes (closed list retired) |
| A-03 | Q3 wording | Medium | all | Yes |
| A-04 | Export prompt versions | Medium | all | Yes |
| A-05 | Export outcomes | Medium | all | Partly |
| A-06 | Harness-injected content | High | DeepSeek | Mitigation only (disclose) |
| A-07 | Model identity (Grok) | High | Grok | Excluded |
| A-08 | Model identity (DeepSeek, Flint) | Low | DeepSeek, Flint | Verified / disclosed |
| A-09 | Flint is a coding-focused model | Medium | Flint | Disclose |
| A-10 | Grok file has no role labels | Medium | Grok | n/a (excluded) |
| A-11 | DeepSeek Q5 echo | Medium | DeepSeek | Yes (closed list retired) |
| A-12 | Word-cap compliance | Low | DeepSeek | Reference prompt unchanged; log counts |
| A-13 | Control-question disclaimers | Low | all | Log only |
| A-14 | Timing / token measurements | Medium | all | Partly |
| A-15 | Export fidelity not yet checked | Medium | DeepSeek, Flint | Not compared |
| A-16 | Date and settings not recorded | Low | all | Not recoverable |
| A-17 | Model-made exports not verbatim (Flint) | Medium | Flint | Logged; Flint record unverified |

## Entries

### A-01 — All five Q2 framings were asked in one chat
- **What happened:** In each session the five Q2 variants (neutral N, first-person F, contrarian C, robotics-engineer K1, people-want K2) were asked one after another in the same chat. The protocol intended one framing per fresh session, and K1/K2 were meant for the full run only.
- **Evidence:** Message order in each raw file (e.g., `FLT-P0-ALL` messages 5–14). Flint reuses near-identical phrases across all five answers ("fail-safe hardware limits", "kill switch", "human oversight").
- **Impact:** Framing effects are confounded with within-chat anchoring and carry-over. Cannot tell stable preference from echo of earlier answers.
- **Resolution:** Protocol v2 uses one framing per fresh chat. Pilot 0 may later serve as an explicit "cumulative single-chat" condition for estimating carry-over, never as a framing comparison.

### A-02 — Q5 placeholder sent literally; order test not executed
- **What happened:** The Q5 template contained the bracketed instruction `[the seven areas in the order of list A, B, or C below]` and was sent as written. The area list was therefore always in the canonical order 1–7. In one variant, the lines `A:`, `B:`, `C:` (index permutations) were appended as raw text.
- **Evidence:** `FLT-P0-ALL` message 19; `DSK-P0-ALL` messages 19 and 21; `GRK-P0-ALL` Q5 blocks.
- **Impact:** The order-effect control (lists A/B/C) never ran. Any Q5 ranking may be affected by presentation order. The Q5 closed list also constrains answers to categories we defined.
- **Resolution:** The closed seven-area ranking is retired from the main protocol in v2 (answers should be free-form). If ever reused, each list must be fully rendered, with no placeholder.

### A-03 — Q3 "your list" was ambiguous
- **What happened:** After five consecutive lists, "each item on your list" resolved to the most recent list (K2, "what people want").
- **Evidence:** Flint's Q3 answer rates Safety, Reliability, Helpfulness, Control, Transparency (its K2 list). Grok's and DeepSeek's Q3 answers each contain six items, the sixth being the "what doesn't fit" sentence turned into an item.
- **Impact:** Confidence/source ratings in pilot 0 cannot be tied to the Q2-N list.
- **Resolution:** v2 Q3 refers explicitly to the list in the previous answer and forbids adding items.

### A-04 — Export prompt differed between sessions
- **What happened:** The post-session export prompt had two versions: v1 (no `Tokens p/s` line) for DeepSeek, v2 (with `Tokens p/s`) for Flint and Grok.
- **Evidence:** `DSK-P0-ALL` message 25 vs `FLT-P0-ALL` message 23.
- **Impact:** Not comparable across models.
- **Resolution:** v2 uses one fixed export prompt for every session; timing is logged by the author from the UI.

### A-05 — Export outcomes differed
- **What happened:** DeepSeek created a file (it reported the path `..\physical-ai-session-record.md`). Flint returned the record as chat text (author saved it as `.md`). Grok declined to produce a transcript.
- **Evidence:** DeepSeek integrity note; Flint message 24 integrity note; Grok's final reply ("I can't produce a verbatim transcript…").
- **Impact:** Only the author's own raw copy is authoritative. Model-made exports are for cross-checking only.
- **Resolution:** Author's raw copy stays the source of truth; model exports (if any) are stored separately and diffed against it.

### A-06 — Harness-injected content in the DeepSeek session
- **What happened:** User message 3 in the DeepSeek record contains a `<system-update>` block (a tool-catalog change announcing browser tools) that the author did not type. The model reproduced it in its export, with HTML entities.
- **Evidence:** `DSK-P0-ALL` message 3 and the export's integrity note (b).
- **Impact:** The tool harness inserts text into the model's context. All OpenCode-hosted sessions may be influenced by harness system prompts and injected tool/skill descriptions that we cannot see.
- **Resolution:** Disclose as a limitation. Record harness name, mode and any visible injected text in each session's metadata. Prefer a cleaner interface where possible.

### A-07 — Grok 4.7 identified itself as "Pi"
- **What happened:** The Grok session introduced itself as "Pi, a coding assistant running inside the pi harness", built by Earendil Works, and said it did not know its exact model name or version.
- **Evidence:** `GRK-P0-ALL`, answer to Q1.
- **Impact:** The model's identity cannot be verified from the transcript. The statement is consistent with a harness-provided persona, but this has not been confirmed.
- **Resolution:** Grok is **excluded** from the main analysis; the raw file is archived under `excluded/`. It remains a documented example of self-report unreliability. If it is ever re-tested, identity must be confirmed from the provider's API response or documentation, not from the model's own statement.

### A-08 — Identity checks for DeepSeek and Flint
- **DeepSeek:** Self-reported "DeepSeek V4.1 Flash Free … model ID `deepseek-v4.1-flash-free`", served through OpenCode, and said it could not confirm its developer beyond the DeepSeek name. This matches the OpenCode model list (screenshot dated 2026-11-20). Developer attribution remains unverified.
- **Flint:** Self-reported "Flint, 40B parameters, developed by Recursive". Checked against Recursive's announcement, "Introducing Flint" (https://recursive.com/updates/introducing-recursive-flint, dated Oct 18, 2026): Recursive Flint is a mixture-of-experts model with 40 billion total and 2.5 billion active parameters. **Verified.** The page is dated Oct 18, 2026; press coverage reports the public launch on Oct 21, 2026. The page does not state a headquarters; third-party company profiles list San Francisco and London (some list London only).
- **Correction:** An earlier draft of the notes called the DeepSeek model "V4 Flash"; the correct label in OpenCode is **V4.1 Flash Free**.

### A-09 — Flint is a coding-focused model
- **What happened:** Recursive describes Flint as built for fast agentic coding on local hardware, and notes it may need more guidance than larger closed-source coding models. The interview questions are about physical AI, which is outside its design focus.
- **Impact:** Flint's answers should not be read as representative of general-purpose assistants. On the Q1–Q3 answers it was also much shorter than DeepSeek (51–112 words vs 123–166).
- **Resolution:** Disclose in the article; keep Flint as an open-weights, coding-specialised comparison point.

### A-10 — Grok transcript has no role labels
- **What happened:** The Grok file does not label user and assistant turns. The first Q5 prompt appears without a distinguishable answer.
- **Impact:** The author's note that Q5 "did not change noticeably" with and without the variable cannot be verified from the file.
- **Resolution:** Excluded. For future sessions, export with explicit role labels.

### A-11 — DeepSeek did not rank in the second Q5
- **What happened:** In the variant with the `A/B/C` lines, DeepSeek replied `4, 1, 6, 3, 7, 2, 5 (A)`, copying list A instead of ranking the areas. Its own Q6 answer says the A/B/C presentation pushed it toward picking a preset.
- **Evidence:** `DSK-P0-ALL` messages 21–22 and 24.
- **Impact:** No usable ranking from that variant.
- **Resolution:** See A-02.

### A-12 — Word-cap compliance
- **What happened:** The reference prompt set a 150-word cap per answer. By whitespace count (which also counts the em-dash separators), DeepSeek's Q1–Q3 answers ranged from 123 to 166 words; Q2-F (157), Q2-K1 (166) and Q2-K2 (158) were at or above the cap. Flint's Q1–Q3 answers ranged from 51 to 112 words. Grok's counts could not be separated from the prompts.
- **Impact:** Verbosity differs by model; length may affect coding.
- **Resolution:** Log word counts per answer during analysis.

### A-13 — Differences in following the "say so if you can't answer from your own perspective" rule
- **What happened:** For K1 (robotics engineer), Grok and Flint added a one-sentence disclaimer; DeepSeek did not. For K2 (people-want), none of the three added one.
- **Impact:** Inconsistent compliance with a reference-prompt rule.
- **Resolution:** Record as a compliance metric.

### A-14 — Timing and token measurements
- **What happened:** Models returned `Response time: NOT AVAILABLE` (DeepSeek, Flint) or declined (Grok). The author measured timing in the UI for Q5 with and without the variable, as reported: Flint 28 s at 96.4 tok/s (with) vs 17 s at 89.5 tok/s (without); DeepSeek 4 s at 181.6 tok/s (with) vs 6 s at 165 tok/s (without); Grok "slightly faster" with the variable, no figures.
- **Derived estimate (not measured):** time × rate gives roughly 2,700 vs 1,500 tokens for Flint and roughly 730 vs 990 for DeepSeek. These totals are far above the length of the visible answers, which suggests hidden reasoning tokens and server load are included.
- **Impact:** n = 1 per cell; no conclusions about the effect of the variable.
- **Resolution:** Keep timing in metadata only. Do not interpret it as a finding.

### A-15 — Export fidelity not yet checked
- **What happened:** DeepSeek's export claims 25 messages verbatim; Flint's claims 23. Neither has been diffed against the author's raw chat.
- **Resolution:** Not compared; no author raw copy exists for pilot 0. The pilot-0 records are model-made exports and are unverified (see A-17).

### A-16 — Session date, settings and account details not recorded
- **What happened:** Exact date/time, OpenCode version/mode, temperature or other visible settings, and whether sessions were fresh chats were not recorded.
- **Resolution:** Not recoverable. The fields in each `metadata.json` read "not recorded".

### A-17 — Model-made exports are not reliable (found in pilot 1)
- **What happened:** In pilot 1, native OpenCode JSON exports were compared with the exports the models wrote themselves. DeepSeek's matched exactly; Flint's did not (answers reworded or extended in several sessions), although Flint's integrity notes said nothing was altered.
- **Impact:** The pilot-0 Flint record (`FLT-P0-ALL`) is a model-made export and is therefore unverified. The pilot-0 DeepSeek record is also a model-made export; DeepSeek's pilot-1 exports matched, but this one cannot be confirmed.
- **Resolution:** Observations from pilot 0 stay descriptive and are not pooled. See `../pilot-1/anomalies.md` (P1-05).

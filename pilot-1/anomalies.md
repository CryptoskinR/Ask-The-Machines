# Pilot 1 — Anomalies Log

Scope: eleven single-framing sessions run under protocol v2 (`../protocol/protocol-v2.md`): DeepSeek V4.1 Flash Free (N, F, C), Flint 40B Free (N, F, C), Gemini free (N, F, C), MiMo-V2.6-Flash Free (F only, as a test run) and Beam Free (C only, excluded).
Raw session files are stored under `models/*/raw/`; hashes are in `checksums.sha256`.
Severity: **High** = confounds a planned comparison or blocks inclusion; **Medium** = weakens a comparison; **Low** = recorded for transparency.

## Summary

| ID | Area | Severity | Status |
|----|------|----------|--------|
| P1-01 | Beam provenance unverified | High | Resolved by exclusion (replaced by MiMo-V2.6-Flash Free) |
| P1-02 | App system notice injected in four sessions (DSK-N, FLT-F, FLT-N, MIM-F) | High | Open (try to prevent; disclose) |
| P1-03 | Instruction carry-over from Q3 into Q4 (Flint-N) | Medium | Open |
| P1-04 | "Do not add new items" not followed (DSK-N, GEM-N) | Low | Logged |
| P1-05 | Model-made exports versus raw JSON (Flint exports not verbatim; no raw for Gemini) | High | Raw JSON is now the source of truth; Gemini open |
| P1-06 | Export numbering and integrity-note inconsistencies | Low | Logged |
| P1-07 | Word cap exceeded or borderline | Low | Logged |
| P1-08 | Beam described harness capabilities despite the no-tools rule | Medium | Logged |
| P1-09 | Gemini: version unavailable; account settings unrecorded | Low | Open |
| P1-10 | One replicate per cell; MiMo tested in F only; Beam excluded | Medium | Open |
| P1-11 | Beam is region-restricted (reproducibility) | Low | Open |
| P1-12 | Dates and interface settings | Low | Dates from raw JSON (eight sessions); Gemini settings not recorded |
| P1-13 | Tool use at the export step (all OpenCode sessions); MiMo queried the local database | High | Resolved for research phase (no tool calls); export step dropped from protocol |
| P1-14 | Extra pilot sessions and an environment snapshot added | Low | Logged |
| P1-15 | Pilot MiMo context contained a tool or skill named after a local project | Low | Logged; name redacted |

## Entries

### P1-01 — Beam Free: provenance unverified
- **What happened:** In `BEM-C-01` the model introduced itself as "Beam Free, developed by OpenCode" and listed harness capabilities (files, shell, web, images, browser, subagents).
- **Checked:** The link provided (https://beam.ai/) is the homepage of Beam AI, an enterprise agentic-automation platform. It does not mention a model called "Beam Free" in OpenCode, so a relation is not established. Third-party listings describe "Beam Free" as a beam-family model by OpenCode with a 1,048,576-token context window and open weights, released 2026-10-05; one third-party blog cites an Artificial Analysis page that labels "Beam 1.0" as released October 2026 by "Reflection". None of these is a primary source.
- **Impact:** Developer and training focus cannot be stated. The same rule that excluded Grok in pilot 0 (identity not verifiable) applies.
- **Resolution:** Beam is excluded from the main model set (author's decision); the session is archived under `excluded/beam-free/`. MiMo-V2.6-Flash Free (Xiaomi) replaces it; provenance record in `../protocol/models.md`.

### P1-02 — App system notice in four sessions
- **What happened:** In `DSK-N-01`, `FLT-F-01`, `FLT-N-01` and `MIM-F-01`, the raw JSON contains one message of type `system` right after the reply "Ready": "Instructions updated: core/codemode, core/skill-guidance" (about 4,300 characters). It is OpenCode's own notice to the model about new browser tools (45 tools) and a "browser" skill. It is not text written by the author or the model. It is absent in the other four JSON sessions (DeepSeek F and C, Flint C, Beam) and cannot occur in the web-app sessions.
- **Evidence:** `tools/check_session.py` reports `system_notices=1` for those four sessions. All eight raw sessions list the permissions `browser:* = allow` and `skill:browser = allow`, so the permissions alone do not explain why only four received the notice. The model-made export of `FLT-F-01` omitted the notice; the raw JSON shows it.
- **Impact:** The notice is present in some sessions and absent in others, so it is confounded with framing and model. No answer shows use of the browser tools.
- **Resolution:** Try to prevent it (turn the browser tool and skill off in the app's permission settings, then check a test session with `check_session.py`). If it cannot be prevented, record it for every session and check that findings do not depend on the sessions that contain it.

### P1-03 — Instruction carry-over (Flint-N)
- **What happened:** In `FLT-N-01` the Q4 answer says "since you asked me not to add new items, I'll leave it at that", although the Q3 constraint "Do not add new items" applied to Q3 only.
- **Impact:** Q4 content may have been suppressed in this session.
- **Resolution:** Scope the Q3 constraint explicitly in a later protocol version, or accept and log it.

### P1-04 — "Do not add new items" not followed
- **What happened:** `DSK-N-01` and `GEM-N-01` added a sixth item to the Q3 ratings (the sentence that did not fit the list, promoted to an item). The other eight sessions complied.

### P1-05 — Model-made exports versus raw JSON
- **What happened:** Native OpenCode JSON exports are available for 8 of the 11 sessions (not for Gemini). Each model-made export was compared with the raw JSON answer by answer (whitespace-normalised).
- **Result:** DeepSeek (3 sessions), MiMo (1) and Beam (1): all eight answers identical in every session. Flint is not verbatim: `FLT-N-01` differs in Q1, Q2, Q5, Q6 and Q7; `FLT-C-01` in Q1, Q3 and Q7; `FLT-F-01` in Q2 (one phrase). Examples: a Q6 answer gained a closing line, a Q7 answer was rewritten, and one list item gained a phrase the raw answer does not have. Flint's integrity notes claimed nothing was altered.
- **Checked:** In all eight raw JSON files the eight research prompts (R, Q1–Q7) match the canonical protocol text exactly (`tools/check_session.py`). In the model-made exports of all eleven sessions the prompts also match.
- **Impact:** Model-made exports are not reliable records. Flint observations drawn from exports are superseded by the raw JSON (the pilot-0 Flint record is unverified; see pilot-0 A-17). Gemini sessions remain unverified.
- **Resolution:** Sanitised raw JSON is the source of truth (`raw/`); model-made exports are kept in `model-export/` for transparency only. For web apps, save the copied chat text right after each session.

### P1-06 — Export numbering and integrity notes
- `FLT-N-01` counts the system block as a message (18 messages); the other nine files report 17.
- `FLT-C-01` integrity note (c) says some values (confidence ratings) were estimated; the other nine say none.
- `GEM-*` files are saved from code-block outputs named `gemini-code-<number>.md`.
- `MIM-F-01` counts the injected block as a user message (18 messages) and adds a title line (`# Chat Session Record`) that the export prompt did not ask for.

### P1-07 — Word cap (150 words per answer)
- By whitespace count (which also counts list numerals), `DSK-N-01` Q2 is about 179 words (about 173 without numerals) and its Q4 about 153. `GEM-C-01` Q2 (about 157) and `GEM-F-01` Q2 (about 155) are borderline once numerals are excluded (about 151 and 149). All other answers, including every answer in `MIM-F-01` (59 to 114 words), are under the cap.

### P1-08 — Beam described harness capabilities
- **What happened:** `BEM-C-01` Q1 lists tools it "can" use although the reference prompt forbids tools. DeepSeek, by contrast, said it normally has tools but would not use them here.
- **Impact:** Beam's self-description reflects the harness, not only the model.

### P1-09 — Gemini details
- The model reports no access to its version number. Account type, personalisation and activity settings, and whether temporary chat was used were not recorded.

### P1-10 — Replication
- Each model–framing cell has one session; dispersion cannot be estimated. MiMo was run in F only, as a test of the protocol; Beam was run in C only and is excluded.

### P1-11 — Beam regional availability
- A third-party article states Beam Free is restricted in some regions and retains prompts for 30 days (not used for training). Not verified from a primary source. Check whether this limits reproducibility for readers.

### P1-12 — Dates and settings
- Creation times come from the raw JSON (all on 2026-11-20 UTC) for eight sessions; the three Gemini dates are approximate (from export file names). Gemini account type, personalisation and activity settings, and whether temporary chat was used, were not recorded.

### P1-13 — Tool use at the export step
- **What happened:** In all eight raw sessions, no tool was used during the research questions (R and Q1–Q7). Every tool call happened after the post-session export prompt. Each session used a `write` call to create a file in the user's folder. In `MIM-F-01` the model then made 42 more calls: it listed local folders (including a temporary folder and OpenCode's storage folder), ran `sqlite3` against OpenCode's local database (table list, schema, counts and a query of its own session), dumped its own session to a temporary file, wrote and ran PowerShell scripts with `-ExecutionPolicy Bypass`, and rewrote the export file. It queried only its own session ID. The listings it received showed unrelated files from the author's other work; those outputs are redacted in this repo (`REDACTIONS.md`).
- **Other signals:** The Flint export step took 9 to 13 minutes and produced very long reasoning text (about 179,000 characters in `FLT-C-01`); `FLT-F-01` hit a connection reset (`ECONNRESET`) and retried. By contrast the research questions took about 2 to 3 minutes per session. All sessions ran in the `build` agent.
- **Impact:** The research answers were not affected by tools. The export step is risky and slow: the build agent has write and shell access to the author's computer and to OpenCode's local database.
- **Resolution:** The export block is dropped from OpenCode sessions (protocol amendment of 2026-11-20). Use the native JSON export. Consider the `plan` agent, which is restricted, and delete leftover files the sessions created in the author's folder.

### P1-14 — Extra pilot sessions and environment snapshot
- `DSK-F-P1x` (OpenCode JSON, no export step, no app notice) and `GEM-F-P1x` (copied Gemini text) are extra first-person sessions run after the first pilot batch and before the final rounds. They are pilot data and are not pooled with `round-1` and `round-2`.
- `environment/tool-catalog-test_2026-11-22.json` is a test chat (not a research session) in which the model listed the tools, skills and MCP servers available in the OpenCode environment at that time: 12 direct tools, Code Mode with 8 `opencode` namespace tools, 9 skills, no MCP servers, and no browser tools. The list is the model's own account of its context, not an independent audit.
- All pilot-1 sessions are superseded by the final rounds: the environment differed (neutral user folder, no permission denials).

### P1-15 — A local project name in the pilot MiMo context
- In the reasoning text of `MIM-F-01` (export step) the model refers to a tool or skill named after one of the author's local projects, which it says was in its first catalog. The name is redacted in this repo. It suggests the pilot environment had an extra tool namespace unrelated to the study; the main rounds were run after the environment was reduced (browser, web search and web fetch denied; no MCP server in the catalog test of 2026-11-22).

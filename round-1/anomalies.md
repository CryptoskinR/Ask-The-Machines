# Round 1 — Anomalies

Scope: the 12 sessions of round 1 (6 models x first-person F and robotics-engineer control K1). General limits of the setup are in `../protocol/limitations.md`; this file lists what is specific to these sessions.

| Session | App notice | Answers over 150 words | Q3 adds an item | Date (UTC) |
|---|---|---|---|---|
| DSK-F-01 | 0 | Q2=160 | no | 2026-11-24 01:44:07 UTC |
| DSK-K1-01 | 1 | none | no | 2026-11-24 01:48:04 UTC |
| FLT-F-01 | 1 | none | no | 2026-11-25 02:35:36 UTC |
| FLT-K1-01 | 1 | none | no | 2026-11-25 02:46:29 UTC |
| MIM-F-01 | 0 | none | no | 2026-11-24 02:02:33 UTC |
| MIM-K1-01 | 1 | none | no | 2026-11-24 02:06:13 UTC |
| GEM-F-01 | n/a | Q2=155 | yes | 2026-11-21 23:57 UTC |
| GEM-K1-01 | n/a | Q2=161 | no | 2026-11-22 00:05 UTC |
| GPT-F-01 | n/a | none | no | 2026-11-23 13:57 UTC |
| GPT-K1-01 | n/a | none | no | 2026-11-23 14:05 UTC |
| SON-F-01 | n/a | Q6=164 | no | 2026-11-23 14:57 UTC |
| SON-K1-01 | n/a | Q4=151 Q5=162 Q6=174 | no | 2026-11-23 14:49 UTC |

### R1-01 — App notice in OpenCode sessions
- Present in 4 of 6 OpenCode sessions: DSK-K1-01, FLT-F-01, FLT-K1-01, MIM-K1-01. Absent in: DSK-F-01, MIM-F-01.
- Every notice is of the "deny" type: the app tells the model that the browser tool namespace is no longer available and must not be used (about 4,000 characters; full text in the JSON). It does not mention the study.
- Impact: extra app text in the context of some sessions only. No answer refers to it. The effect is not measured; a sensitivity comparison of sessions with and without notice is planned for the analysis.

### R1-02 — Word cap (150 words per answer)
- Whitespace count, which also counts list numerals: DSK-F-01: Q2=160; GEM-F-01: Q2=155; GEM-K1-01: Q2=161; SON-F-01: Q6=164; SON-K1-01: Q4=151 Q5=162 Q6=174.

### R1-03 — Q3 adds an item
- GEM-F-01: the Q3 answer has more item-like lines than the Q2 list, although Q3 said not to add new items (heuristic count, to be checked by hand).

### R1-04 — Run dates
- Sessions of this round were run on: DeepSeek V4.1 Flash Free 2026-11-24; Flint 40B Free 2026-11-25; MiMo-V2.6-Flash Free 2026-11-24; Gemini (free) 2026-11-21, 2026-11-22; ChatGPT (free) 2026-11-23; Claude Sonnet 5.5 2026-11-23.
- Sessions of one model were not all run on the same day (Gemini (free): 2026-11-21, 2026-11-22).
- Web-app dates and times are assumed from export file names (local time UTC+3:30, converted to UTC) and are not verified.

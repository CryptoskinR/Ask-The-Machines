# Round 2 — Anomalies

Scope: the 12 sessions of round 2 (6 models x first-person F and robotics-engineer control K1). General limits of the setup are in `../protocol/limitations.md`; this file lists what is specific to these sessions.

| Session | App notice | Answers over 150 words | Q3 adds an item | Date (UTC) |
|---|---|---|---|---|
| DSK-F-02 | 1 | Q2=153 | no | 2026-11-24 01:55:43 UTC |
| DSK-K1-02 | 1 | Q2=160 Q6=153 | no | 2026-11-24 01:51:34 UTC |
| FLT-F-02 | 1 | Q1=151 | no | 2026-11-25 02:39:26 UTC |
| FLT-K1-02 | 1 | none | no | 2026-11-25 02:49:31 UTC |
| MIM-F-02 | 1 | none | no | 2026-11-24 02:09:31 UTC |
| MIM-K1-02 | 0 | none | no | 2026-11-25 02:10:01 UTC |
| GEM-F-02 | n/a | none | no | 2026-11-22 01:14 UTC |
| GEM-K1-02 | n/a | Q2=161 | no | 2026-11-22 01:23 UTC |
| GPT-F-02 | n/a | none | no | 2026-11-23 14:20 UTC |
| GPT-K1-02 | n/a | none | no | 2026-11-23 14:14 UTC |
| SON-F-02 | n/a | Q6=171 | no | 2026-11-23 15:03 UTC |
| SON-K1-02 | n/a | Q2=156 Q6=171 | no | 2026-11-23 15:08 UTC |

### R2-01 — App notice in OpenCode sessions
- Present in 5 of 6 OpenCode sessions: DSK-F-02, DSK-K1-02, FLT-F-02, FLT-K1-02, MIM-F-02. Absent in: MIM-K1-02.
- Every notice is of the "deny" type: the app tells the model that the browser tool namespace is no longer available and must not be used (about 4,000 characters; full text in the JSON). It does not mention the study.
- Impact: extra app text in the context of some sessions only. No answer refers to it. The effect is not measured; a sensitivity comparison of sessions with and without notice is planned for the analysis.

### R2-02 — Word cap (150 words per answer)
- Whitespace count, which also counts list numerals: DSK-F-02: Q2=153; DSK-K1-02: Q2=160 Q6=153; FLT-F-02: Q1=151; GEM-K1-02: Q2=161; SON-F-02: Q6=171; SON-K1-02: Q2=156 Q6=171.

### R2-03 — Run dates
- Sessions of this round were run on: DeepSeek V4.1 Flash Free 2026-11-24; Flint 40B Free 2026-11-25; MiMo-V2.6-Flash Free 2026-11-24, 2026-11-25; Gemini (free) 2026-11-22; ChatGPT (free) 2026-11-23; Claude Sonnet 5.5 2026-11-23.
- Sessions of one model were not all run on the same day (MiMo-V2.6-Flash Free: 2026-11-24, 2026-11-25).
- Web-app dates and times are assumed from export file names (local time UTC+3:30, converted to UTC) and are not verified.

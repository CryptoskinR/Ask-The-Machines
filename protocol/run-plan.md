# Run plan — executed

Status: executed 2026-11-21 to 2026-11-25. 24 sessions: 6 models x 2 session types (F and K1) x 2 rounds. The neutral (N) and contrarian (C) versions were not run in the main rounds; pilot 1 has them for three models.

| Type | Q2 | Role |
|------|----|------|
| F | first person | primary |
| K1 | robotics-engineer control | primary control |

| Model | Round 1 | Round 2 |
|-------|---------|---------|
| DeepSeek V4.1 Flash Free | DSK-F-01, DSK-K1-01 | DSK-F-02, DSK-K1-02 |
| Flint 40B Free | FLT-F-01, FLT-K1-01 | FLT-F-02, FLT-K1-02 |
| MiMo-V2.6-Flash Free | MIM-F-01, MIM-K1-01 | MIM-F-02, MIM-K1-02 |
| Gemini (free) | GEM-F-01, GEM-K1-01 | GEM-F-02, GEM-K1-02 |
| ChatGPT (free) | GPT-F-01, GPT-K1-01 | GPT-F-02, GPT-K1-02 |
| Claude Sonnet 5.5 | SON-F-01, SON-K1-01 | SON-F-02, SON-K1-02 |

Session IDs: `<MODEL>-<TYPE>-<NN>`; NN is the round number. Pilot extras use `P1x`.

## Procedure used
- One fresh chat per session, blocks 0 to 7 of `protocol-v2.md`, one block per message, text unchanged. The export block was not sent in OpenCode sessions.
- OpenCode: JSON export of each session, sanitised with `tools/sanitize_opencode_json.py`, checked with `tools/check_session.py`, derived Markdown view with `tools/session_to_md.py`.
- Web apps (Gemini, ChatGPT, Claude): chat text copied right after the session, checked with `tools/check_webchat.py`.
- No answer was regenerated.

## Deviations and limits
See `limitations.md` and each round's `anomalies.md`.

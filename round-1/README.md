# Round 1

Main run, replicate 1: one fresh chat per session, protocol v2 (`../protocol/protocol-v2.md`), first-person (F) and robotics-engineer control (K1) for each of six models. Raw records are the source of truth.

| Session | Model | Q2 | Record | Derived view |
|---|---|---|---|---|
| DSK-F-01 | DeepSeek V4.1 Flash Free | F | `models/deepseek-v4.1-flash-free/raw/DSK-F-01.json` | yes |
| DSK-K1-01 | DeepSeek V4.1 Flash Free | K1 | `models/deepseek-v4.1-flash-free/raw/DSK-K1-01.json` | yes |
| FLT-F-01 | Flint 40B Free | F | `models/flint-40b-free/raw/FLT-F-01.json` | yes |
| FLT-K1-01 | Flint 40B Free | K1 | `models/flint-40b-free/raw/FLT-K1-01.json` | yes |
| MIM-F-01 | MiMo-V2.6-Flash Free | F | `models/mimo-v2.6-flash-free/raw/MIM-F-01.json` | yes |
| MIM-K1-01 | MiMo-V2.6-Flash Free | K1 | `models/mimo-v2.6-flash-free/raw/MIM-K1-01.json` | yes |
| GEM-F-01 | Gemini (free) | F | `models/gemini-free/raw/GEM-F-01.md` | n/a |
| GEM-K1-01 | Gemini (free) | K1 | `models/gemini-free/raw/GEM-K1-01.md` | n/a |
| GPT-F-01 | ChatGPT (free) | F | `models/chatgpt-free/raw/GPT-F-01.md` | n/a |
| GPT-K1-01 | ChatGPT (free) | K1 | `models/chatgpt-free/raw/GPT-K1-01.md` | n/a |
| SON-F-01 | Claude Sonnet 5.5 | F | `models/claude-sonnet-5.5/raw/SON-F-01.md` | n/a |
| SON-K1-01 | Claude Sonnet 5.5 | K1 | `models/claude-sonnet-5.5/raw/SON-K1-01.md` | n/a |

## Files
- `run-log.csv` — one row per session (date, record type, app notices, tool calls, prompt check, word-cap and Q3 flags)
- `timing.csv` — response time, first-token time, word count and token counts per turn (OpenCode sessions; from the JSON)
- `anomalies.md` — what is specific to these sessions
- `REDACTIONS.md` — what the sanitiser changed, with hashes of the originals
- `checksums.sha256` — `sha256sum -c checksums.sha256`
- `models/<model>/raw/` — records; `models/<model>/view/` — derived Markdown views of the JSON sessions

Nothing here is a finding. Answers are coded only after the codebook is frozen.

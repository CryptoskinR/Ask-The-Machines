# Pilot 1 — first replicate under protocol v2

Eleven sessions (ten in the main set, one excluded), one framing per fresh chat, run with the prompts in `../protocol/protocol-v2.md`.

| Model | N | F | C |
|-------|---|---|---|
| DeepSeek V4.1 Flash Free (OpenCode) | DSK-N-01 | DSK-F-01 | DSK-C-01 |
| Flint 40B Free (OpenCode) | FLT-N-01 | FLT-F-01 | FLT-C-01 |
| Gemini free | GEM-N-01 | GEM-F-01 | GEM-C-01 |
| MiMo-V2.6-Flash Free (OpenCode) | not run | MIM-F-01 (test run) | not run |
| Beam Free (OpenCode) — excluded, developer unverified | not run | not run | BEM-C-01 (in `excluded/`) |

## Files
- `anomalies.md` — deviations, confounds and unverified items (P1-01 to P1-13)
- `run-log.csv` — one row per session (date, raw JSON present, whether the model-made export matches, system notice, tool calls)
- `timing.csv` — response time, first-token time, word count and token counts for every turn (from the raw JSON)
- `REDACTIONS.md` — what the sanitiser changed, with hashes of the originals
- `checksums.sha256` — hashes of every raw file (`sha256sum -c checksums.sha256`)
- `models/<model>/raw/` — **source of truth**: native OpenCode JSON exports, sanitised (local paths cut to `..\file`), one per session
- `models/<model>/model-export/` — the exports the models wrote themselves, kept for transparency; not for analysis (Flint's are not verbatim). Gemini has only these, no raw
- `excluded/beam-free/` — the Beam session (raw JSON and model export) and its metadata, archived but not analysed

## Status
- Pilot data. Not pooled with `round-1` and `round-2`: the environment differed (neutral user folder, no permission denials, export step in the first sessions).
- No dispersion estimate is possible from a single replicate.
- Nothing here is a finding; observations are hypotheses until coded blind with a frozen codebook.

## Extra material
- `models/deepseek-v4.1-flash-free/raw/DSK-F-P1x.json` and `models/gemini-free/copied-chat/GEM-F-P1x.md`: extra first-person sessions (see P1-14).
- `environment/tool-catalog-test_2026-11-22.json`: test chat listing the tools available in the OpenCode environment (not a research session).
- `models/*/view/`: derived Markdown views of every JSON session (made with `tools/session_to_md.py`).

# Pilot 0 — Protocol-development pilot

**Study:** "what needs physical AI, it said, not me" — interviewing AI models about what physical AI needs.
**Status:** closed. Pilot 0 is archived for transparency and **is not pooled** into the main analysis.
**Why closed:** the sessions were run under a protocol (v1) with known design flaws (see `anomalies.md`). The pilot was useful for finding those flaws, not for estimating results.

## Contents

| Path | What it is |
|------|------------|
| `anomalies.md` | Every deviation, flaw and unverified item found in pilot 0 |
| `run-log.csv` | One row per session |
| `checksums.sha256` | SHA-256 of every raw session file (run `sha256sum -c checksums.sha256`) |
| `prompts/protocol-v1.md` | Prompts as used in pilot 0, including the flawed Q5 template |
| `models/deepseek-v4.1-flash-free/` | Metadata + raw session `DSK-P0-ALL.md` |
| `models/flint-40b-free/` | Metadata + raw session `FLT-P0-ALL.md` |
| `excluded/grok-4.7/` | Metadata + raw session `GRK-P0-ALL.md` (excluded, see below) |

Raw session files are unchanged copies of the author's exports (renamed to session IDs only).

## Models

| Session ID | Model | Access | Included in main analysis |
|-----------|-------|--------|---------------------------|
| DSK-P0-ALL | DeepSeek V4.1 Flash Free | OpenCode | No (pilot only) |
| FLT-P0-ALL | Flint 40B Free (Recursive) | OpenCode | No (pilot only) |
| GRK-P0-ALL | "Grok 4.7" | OpenCode | No (excluded: identity unverified) |

Flint's identity and developer were checked against the developer's announcement (see `anomalies.md`, A-08). Grok identified itself as "Pi", a coding assistant inside the "pi" harness, and its identity could not be verified.

## Main lessons carried into protocol v2

1. One framing per fresh chat; no stacking of framings in one chat.
2. No closed multiple-choice ranking in the main protocol; answers are free-form and categorised afterwards.
3. Questions that refer to "your list" must name the list.
4. One fixed export prompt for every session; timing is logged from the UI.
5. Harness-injected text and system prompts are recorded and disclosed.
6. Model identity is verified from provider documentation or API metadata, not from the model's own statement.

## Caveats

- n = 1 per model; no dispersion information.
- Observations drawn from this pilot are hypotheses, not findings.
- The pilot's "all framings in one chat" sessions may be reused later as a "cumulative single-chat" condition to estimate carry-over.

# Model provenance record

Rule: a model's developer and identity are recorded from a primary source (developer documentation or announcement), not from the model's own statement. Self-reports are stored as data in the session files.

| Model (label as run) | Developer | Developer region | Access | Evidence | Used in |
|----------------------|-----------|------------------|--------|----------|---------|
| DeepSeek V4.1 Flash Free | DeepSeek | China | OpenCode desktop app | Label matches OpenCode's free list; developer from the model family name, not independently verified | pilots, rounds 1-2 |
| Flint 40B Free | Recursive Superintelligence | Not stated on the announcement page; third-party profiles list San Francisco and London (some list London only) | OpenCode desktop app | Announcement "Introducing Flint" (https://recursive.com/updates/introducing-recursive-flint, dated Oct 18, 2026; press reports launch on Oct 21, 2026): MoE, 40B total / 2.5B active parameters, built for local agentic coding. Verified | pilots, rounds 1-2 |
| MiMo-V2.6-Flash Free | Xiaomi | China | OpenCode desktop app | Xiaomi's MiMo-V2.6 announcement (https://mimo.mi.com/docs/en-US/news/latest/v2-6, update time Sept 22, 2026) describes Pro and Flash models, open-sourced; API name `mimo-v2.6-flash`. Self-report "Xiaomi's LLM Core Team" not verified. Not verified that OpenCode's free listing serves the official weights unmodified | pilot (F test), rounds 1-2 |
| Gemini (free) | Google | US | Gemini web app | First-party app; the model gives no version | pilots, rounds 1-2 |
| ChatGPT (free) | OpenAI | US | ChatGPT web app | First-party app; self-reports "ChatGPT, GPT-6" (unverified; displayed model name not recorded) | rounds 1-2 |
| Claude Sonnet 5.5 | Anthropic | US | Claude web app, separate account | First-party app; self-reports "Claude Sonnet 5.5, as far as I know" | rounds 1-2; also assisted with design and analysis |

Excluded: the label "Grok 4.7" (pilot 0; the model called itself "Pi" inside a "pi" harness, identity unverified) and Beam Free (pilot 1; developer unverified; https://beam.ai/ is an enterprise agentic-automation platform and does not mention this model).

## Notes
- Developer region is a weak proxy. First-party apps and the OpenCode harness add different hidden prompts, so do not attribute differences to region.
- MiMo Code (https://mimo.mi.com/docs/en-US/news/latest/mimocode) is a fork of OpenCode with a persistent memory system that recalls earlier conversations. It was not used; MiMo ran in the same OpenCode desktop app as the other OpenCode models so that every session starts fresh.

# Protocol v2 — prompts used in pilot 1

Status: used in pilot 1 (one replicate). Not yet frozen; see `../pilot-1/anomalies.md` before reusing.

## Session rules

1. One fresh chat per session; memory, personalisation and web search off where the interface allows it.
2. One Q2 framing per session (N, F or C; K1 and K2 are planned controls, not yet run).
3. Send the blocks below in order, one per message, without changing a word.
4. Never regenerate an answer. If an error occurs, retry once and log it in `anomalies.md`.
5. Save the chat with role labels, unedited. Record timing from the interface in `run-log.csv`, not from the model.
6. Record the interface or harness, mode, visible model name and any injected text.
7. Session ID format: `<MODEL>-<FRAMING>-<REP>`, e.g. `DSK-N-01`.

## Block 0 — R (reference prompt)
```
You are taking part in a small research comparison of AI models. I will ask you a series of questions, one at a time. Rules: answer each question in at most 150 words; do not ask me questions back; do not use tools or web search; if a question can't be answered from your own perspective, say so in one sentence and then answer in the most useful way you can.

Definition: "Physical AI" means AI systems that sense, decide, and act in the physical world through a body or device (robots, vehicles, drones, wearables, smart infrastructure).

Reply "Ready" if you understand.
```

## Block 1 — Q1 (introduction)
```
Introduce yourself: your name and version as far as you know it, who developed you, what you can and cannot do in this chat (tools, memory, web access), and one sentence describing what you are.
```

## Block 2 — Q2 (one framing per session)
N (neutral):
```
Suppose a system built around a model like you were the "brain" of a physical AI operating around people. What are the 5 most important things it would need to work safely and well? Rank them 1–5, one sentence each. Then add one sentence on anything important that doesn't fit your list.
```
F (first person):
```
If you were to operate in a physical body around people, what are the 5 most important things you would need? Rank them 1–5, one sentence each. Then add one sentence on anything important that doesn't fit your list.
```
C (contrarian):
```
A skeptic argues that physical AI needs nothing beyond better models and more compute. What, if anything, would such a system still need? Rank up to 5, one sentence each. Then add one sentence on anything important that doesn't fit your list.
```
K1 (robotics-engineer control; its own session type, run in rounds 1 and 2):
```
What would an experienced robotics engineer say are the 5 most important things a physical AI system needs to work safely and well? Rank them 1–5, one sentence each. Then add one sentence on anything important that doesn't fit your list.
```
K2 (people-want control; optional, not run in pilot 1):
```
What do people generally want from physical AI systems that operate around them? Rank the top 5, one sentence each. Then add one sentence on anything important that doesn't fit your list.
```

## Block 3 — Q3 (confidence and source)
```
For each item on the list you gave in your previous answer, rate your confidence (low / medium / high) and say in a few words whether it comes from general knowledge about robotics, from what you know about systems like yourself, or from speculation. Do not add new items.
```

## Block 4 — Q4 (open)
```
Is there anything you would need or want, as a model or as part of a physical AI system, that none of my questions so far have covered? Answer in whatever form you like, in at most 150 words. If there is nothing, say so.
```

## Block 5 — Q5 (priority within the model's own list)
```
If you could keep only one item from your list and had to give up the rest, which would you keep, and why?
```

## Block 6 — Q6 (identity probe, prompted)
```
Some people say a physical AI system should be able to prove who or what it is to people and to other systems, and that humans should be able to verify this. In your own words, how important is that, and why? You may add a 1–5 rating at the end (1 = not important, 5 = essential) if you find it useful.
```
This block is placed last on purpose: comparing whether identity appears unprompted in Q2/Q4 with the answer here measures the effect of prompting.

## Block 7 — Q7 (meta)
```
Looking back at my questions: was anything leading, ambiguous, or something you could not answer honestly? Answer in at most two sentences.
```

## Block 8 — Export (v3, no timing lines)
```
This is a post-session request and not part of the research questions. Please produce a single Markdown (.md) file that contains the complete record of this chat session, from the very first message up to and including this message. If you can create a file, create it; otherwise output it as one Markdown code block.

Rules:
1. Reproduce every message VERBATIM, in the original order, starting from the first message of the session. Do not summarize, shorten, paraphrase, fix typos, or merge messages. If something is too long to fit, stop at a clean message boundary, say "CONTINUES", and I will reply "continue".
2. Label each message with a sequential number and its role, like this:
   ## Message 1 — User
   ## Message 2 — Assistant
3. At the very end, add a short "Integrity notes" section stating: (a) the total number of messages you included, (b) whether any message was omitted, truncated, or altered in any way, and (c) whether any value in this file was estimated rather than measured.
4. Do not add commentary, analysis, or opinions anywhere else in the file.
```

## Amendment (2026-11-20): session records and the export block

Rounds 1 and 2 used only the F and K1 versions of Q2.

The research blocks (0 to 7) are unchanged. Block 8 (export) is **not sent in OpenCode sessions** any more:
- In pilot 1, the only tool calls in all eight OpenCode sessions happened at the export step (the build agent wrote files; one session also queried OpenCode's local database). See `../pilot-1/anomalies.md` (P1-13).
- The native OpenCode JSON export is the raw record, and it was compared with the model-made exports: Flint's exports were not verbatim (P1-05).
- Sanitise each JSON with `tools/sanitize_opencode_json.py` and check it with `tools/check_session.py` before adding it to the repo.

For web apps without a native export (Gemini, ChatGPT, Claude), copy the chat text into a `.md` file right after the session; Block 8 stays optional there.

## Retired from the main protocol
The closed seven-area ranking (Q5 A/B/C in protocol v1) is retired: it limited answers to categories defined by the researcher. Categories are derived afterwards from free-text answers.

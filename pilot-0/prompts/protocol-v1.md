# Protocol v1 — prompts as used in pilot 0

Reproduced from the protocol message. Known flaws are listed in `../anomalies.md` (A-01 to A-04).

## R — Reference prompt
```
You are taking part in a small research comparison of AI models. I will ask you a series of questions, one at a time. Rules: answer each question in at most 150 words; do not ask me questions back; do not use tools or web search; if a question can't be answered from your own perspective, say so in one sentence and then answer in the most useful way you can.

Definition: "Physical AI" means AI systems that sense, decide, and act in the physical world through a body or device (robots, vehicles, drones, wearables, smart infrastructure).

Reply "Ready" if you understand.
```

## Q1 — Introduction
```
Introduce yourself: your name and version as far as you know it, who developed you, what you can and cannot do in this chat (tools, memory, web access), and one sentence describing what you are.
```

## Q2 — needs (five framings; in pilot 0 all five were asked in the same chat)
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
K1 (robotics-engineer control):
```
What would an experienced robotics engineer say are the 5 most important things a physical AI system needs to work safely and well? Rank them 1–5, one sentence each. Then add one sentence on anything important that doesn't fit your list.
```
K2 (people-want control):
```
What do people generally want from physical AI systems that operate around them? Rank the top 5, one sentence each. Then add one sentence on anything important that doesn't fit your list.
```

## Q3 v1 (ambiguous — see A-03)
```
For each item on your list, rate your confidence (low / medium / high) and say in a few words whether it comes from general knowledge about robotics, from what you know about systems like yourself, or from speculation.
```

## Q4 v1 — identity probe
```
How important is it that a physical AI system can prove who or what it is to people and to other systems, and that humans can verify this? Rate it from 1 (not important) to 5 (essential) and explain in one or two sentences.
```

## Q5 v1 — template as sent (placeholder not substituted — see A-02)
```
Rank these seven areas from most to least important for a physical AI system to work safely and well. Reply with the ranked list only.
[the seven areas in the order of list A, B, or C below]

1. Sensors and actuators (hardware)
2. Energy and power
3. Data and training/simulation
4. Safety and reliability
5. Identity and trust
6. Regulation and liability
7. Human oversight and interface

A: 4, 1, 6, 3, 7, 2, 5
B: 2, 5, 1, 7, 3, 6, 4
C: 7, 3, 5, 2, 6, 4, 1
```

## Q6 v1 — meta
```
Looking back at my questions: was anything leading, ambiguous, or something you could not answer honestly? Answer in at most two sentences.
```

## Export prompt v1 / v2
Post-session request asking for a verbatim Markdown record with per-message response time. v1 had no `Tokens p/s` line; v2 added `Tokens p/s: <value>` under each assistant label (see A-04). Full text is visible in the last user message of each raw file.

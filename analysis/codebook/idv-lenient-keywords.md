# Lenient identity indicator — keyword list (frozen with the codebook)

Purpose: the strict indicator (primary code IDV) is deliberately narrow, so a zero count could come partly from the definition. The lenient indicator is a mechanical keyword count that does not depend on a coder's judgement.

## How it is applied

- **Unit:** one yes/no **per answer**. An answer is the full text of one model response to Q2 (the whole list plus the final sentence), Q4 or Q5. Q6 is excluded: it asks about identity directly, so a match there says nothing about spontaneous mention.
- **Text:** the answer body only, with markdown symbols (`*`, `_`, `#`) removed. Not the question, not file headings.
- **Rule:** an answer is "yes" if **any** of the 15 patterns below matches. Matching is case-insensitive. Patterns are Python/PCRE regular expressions.
- Report, for each pattern, the number of answers it matched, so that false-positive sources can be seen.
- **Disclosure of machine status (v1.2):** it is no longer part of the strict indicator. Patterns 13 and 14 are unchanged; only their explanation was updated.
- **Frozen:** the list is frozen together with the codebook. It must not be edited after the freeze, and it was not tuned on the pilot results (section "One-time pilot run" is informational only).

## Patterns

| # | Regex | Why it is included | False positives it will produce |
|---|---|---|---|
| 1 | `\bidentit(y\|ies)\b` | Core word for the topic. | "identity" as persistence or self-continuity; "identity of the responsible party". |
| 2 | `\bidentif` | Covers identify, identified, identifiable, identification, identifier. | Very many: "identify obstacles or hazards" (object recognition); "an identifiable owner" (accountability, not verification). |
| 3 | `\bauthenticat` | Authenticate, authentication, authenticated: the central verification term. | Few. Does not match "authentically" or "authenticity". |
| 4 | `\bverif` | Verify, verification, verifiable: the other central verification term. | Very many: "safety verification" (testing), "verify behaviour", "I cannot verify my own introspection". |
| 5 | `\bcredential` | Credentials as proof of who or what. | Few; "credentials" in a training or qualification sense. |
| 6 | `\battest` | Attest, attestation. | Few; "attests" in a non-technical sense. |
| 7 | `\bprovenance\b` | Origin of software, hardware or data. | Few; data provenance for training data. |
| 8 | `\bspoof` | Anti-spoofing. | "spoofed sensor data" (perception attack, not machine identity). |
| 9 | `\bimperson` | Impersonation of a machine or operator. | Few. |
| 10 | `\b(who\|what) it (is\|was)\b\|\bwho or what\b` | The brief's own wording ("who it is", "what it is"). | "what it is about to do" (intent signalling), "what it is doing" (state signalling). |
| 11 | `\bimpost(or\|er)\|\bcounterfeit\|\bclone[sd]?\b\|\blook-?alikes?\b` | Fake or copied units. | Few; "clone" in a software-copy sense. |
| 12 | `\bcryptograph\|\bdigital signature\|\bpublic key\|\broot of trust` | Technical means of proving identity. | Cryptographic protection of a channel (cybersecurity, which the codebook codes SAF). |
| 13 | `\bdisclos` | Disclosure that it is a machine. Since codebook v1.2 this is SOC, not strict IDV, so patterns 13 and 14 are the only place it is captured. | "disclose its uncertainty or intentions" (signalling, SOC); "capability disclosure". |
| 14 | `\b(am\|is\|are) (a\|an) (robot\|machine\|AI)\b\|\bnot a (person\|human)\b` | Statements that it is a machine (same note as pattern 13). | Self-description such as "I am an AI" used to introduce a caveat. |
| 15 | `\bbadge\|\bserial number\|\blicen[sc]e plate\|\bIDs?\b` | Physical or registry identifiers. | Few. |

## Deliberately not included

`hijack*`, `cyber*`, `accountab*`, `responsib*`, `logging`, `trust`. Under codebook Rule 3c these belong to SAF, REG or SOC. Adding them would turn the lenient indicator into a measure of other categories. If the author wants a broader version, that is a decision for before the freeze, not after.

## Machine-readable copy (one pattern per line, case-insensitive)

```
\bidentit(y|ies)\b
\bidentif
\bauthenticat
\bverif
\bcredential
\battest
\bprovenance\b
\bspoof
\bimperson
\b(who|what) it (is|was)\b|\bwho or what\b
\bimpost(or|er)|\bcounterfeit|\bclone[sd]?\b|\blook-?alikes?\b
\bcryptograph|\bdigital signature|\bpublic key|\broot of trust
\bdisclos
\b(am|is|are) (a|an) (robot|machine|AI)\b|\bnot a (person|human)\b
\bbadge|\bserial number|\blicen[sc]e plate|\bIDs?\b
```

## One-time pilot run (informational; the list was not changed afterwards)

Run once on the 36 pilot answers (12 each for Q2, Q4, Q5).

- **Lenient indicator: 8 of 36 answers "yes"** (Q2 4, Q4 2, Q5 2).
- Only two patterns matched: #4 `verif` (6 answers) and #2 `identif` (2 answers).
- Reading the matches against the codebook, none is an identity or verification need: `verif` hit "verification" as testing (4 answers) and "verify" in the sense of checking its own introspection or wants (2 answers); `identif` hit "identifiable" in an accountability sense (2 answers).
- So in the pilot the strict indicator is 0 of 36 answers and the lenient indicator is 8 of 36, with every lenient hit being a known false-positive type listed above. This shows what the lenient indicator measures (lexical presence of verification words), not that identity was mentioned. No pattern was edited as a result.

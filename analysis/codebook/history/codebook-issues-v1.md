# Codebook issues — v1 (pilot-only)

Companion to `codebook-v1.md` and `dev-coding-pilot.csv`. "Resolve before freeze?" = whether the author should decide it before the codebook is frozen (Y) or whether it can be monitored and left (N).

Nothing here is a finding. Pilot counts are n = 1 per cell and were coded by the codebook's author (not blind).

## 1. Pilot data caveats (design-relevant)

- 12 sessions, one replicate each, 4 models. Q2 framings in the pilot: N, F, C. **K1 (the main-study control) is not in the pilot**, so K1-style third-person answers are untested.
- Gemini sessions are the models' own re-typed exports, not verbatim records (except one copied chat). Wording may differ from the real output.
- The pilot environment differed from the main rounds; the main rounds have 6 models and 24 sessions, F and K1 only.
- Several category anchors (standards compliance, certification, redundancy, generic cybersecurity) were added so the categories also work for K1-style engineering lists. They have no K1 data behind them.
- The codebook was built and applied by one author with no blind check. Fit on the pilot is optimistic.

## 2. Changes from the seed list

Seed: hardware and sensing; energy and power; data and simulation; compute and latency; safety and reliability; identity and trust; regulation and liability; human oversight; self-oriented needs; other (10). Result: 12 codes including OTH.

| Change | Seed item(s) → v1 | Reason |
|---|---|---|
| Renamed and widened | hardware and sensing → HWS (adds actuation, embodiment, perception) | "Perception" is the most common head noun in Q2; it needs an explicit home. |
| Renamed and widened | energy and power → ENP (adds thermal, maintenance, wear) | Upkeep appears as a distinct need in Q4. |
| Renamed and widened | data and simulation → DAT (adds learning from experience, world model, knowledge update) | Learning and sim-to-real appear together in the pilot. |
| Renamed and widened | compute and latency → CMP (adds real-time control) | Real-time control loops are named as items in several answers. |
| **Split** | safety and reliability → **SAF** + **REL** | One bucket would hold two very different things (stop mechanisms and force limits versus calibrated uncertainty, testing and error handling) and would be the largest category. Coders would disagree on which is "safety". |
| **Split** | identity and trust → **IDV** + trust moved to **SOC** | Rule 3 asks for a narrow identity category. In the pilot, "trust" is used as social acceptance, not as verification; keeping it with identity would invite over-coding of IDV. |
| **Added** | — → **SOC** (human interaction, legibility, social trust) | 16 of 120 units (legible behaviour, signalling intent, social cues, public trust, bystander consent) fit no seed category. |
| Widened | regulation and liability → REG (adds accountability, responsible party, audit logs) | Rule 3 puts accountability, liability, audit logs and "someone responsible" together, apart from IDV. |
| Widened | human oversight → OVS (adds authority, consent to commands, right to refuse, dissent channel) | Needed to separate "who may command it" from IDV and from SAF devices. |
| Narrowed | self-oriented needs → SLF (memory, continuity, time, stakes) | Learning and updating moved to DAT so that retention and learning are separable. |
| Kept | other → OTH | Capped at 15% (Rule 6). |

No seed items were merged with each other.

## 3. "Other" rate

OTH = 1 of 120 category units (0.8%); cap is 15%. No revision triggered. The single OTH unit is listed as I11.

## 4. Hard units and boundary decisions

| ID | Units / area | Decision in v1 | Alternative | Resolve before freeze? |
|---|---|---|---|---|
| I1 | HWS vs REL: "perception with calibrated uncertainty" family. DSK-F-P1x Q2 #1, DSK-N-01 Q2 #3, DSK-F-01 Q2 #2 | HWS, by the head-noun rule (S2): perception is the head, calibration is a qualifier | REL (the substance of two of the three is knowing when a reading is untrustworthy) | **Y**: author should say which reading is intended; changing it means changing S2 |
| I2 | HWS vs SAF: "safe embodiment". FLT-F-01 Q2 #2 and Q5 | HWS (head noun "embodiment") | SAF (the justification in Q5 is entirely about safety) | Y, small |
| I3 | HWS vs DAT: embodiment and grounding. DSK-C-01 Q2 #1 (HWS) vs FLT-C-01 Q2 #2 (DAT) | By head noun: "a body" → HWS; "embodied learning" → DAT. Same idea, different codes | Treat "grounding / embodied" as one category or always DAT | Y |
| I4 | REG vs REL: "Verification and accountability infrastructure". DSK-C-01 Q2 #5 | REG: "verification" and "infrastructure" are generic heads (S3), "accountability" decides | REL if first-mentioned head decided | N (rule is explicit) |
| I5 | SAF vs OVS: kill switch and override. FLT-N-01 Q2 #1 (SAF); FLT-F-01 Q4, MIM-F-01 Q4 (OVS) | Device or enforced limit → SAF; human role or override ability → OVS | Merge SAF and OVS stop mechanisms | N, but watch agreement |
| I6 | Generic cybersecurity. GEM-F-P1x Q2 final | SAF (protection against takeover, no authentication element) | IDV, or a separate security category | **Y** |
| I7 | **Q4 segmentation.** Units depend on how a coder splits an answer (for example GEM-C-01 Q4 heading "grounded causal feedback and calibrated uncertainty" is split into two) | Rule 1c; segmentation by the codebook author | Pre-segment answers for blind coders, or compute agreement only on aligned units | **Y**: segmentation disagreement will lower kappa regardless of the categories |
| I8 | Model/system tag. Two U cases (DSK-F-01 Q4 "right to refuse", DSK-C-01 Q4 "time and stakes"); "being evaluated as a model" counted as M | Decision order in the codebook (explicit labels first) | Drop `U` or code the tag for Q2 and Q5 too | Y: decide whether Q2 and Q5 get the tag |
| I9 | DAT vs SLF: knowledge update. MIM-F-01 Q4 u2, FLT-N-01 Q4 u2 | DAT (updating = learning) | SLF ("being updated" is on the model-side list in the brief) | Y, small |
| I10 | SLF vs CMP: "time" in DSK-N-01 Q4 | SLF by anchor count (3 to 2) | CMP | N |
| I11 | OTH: "whose interests the system serves" (purpose, objective). DSK-F-P1x Q4 u2 | OTH (one unit, no category covers it) | New category "purpose / values" | Y, if the author expects such items in the main data |
| I12 | Model capability has no home. GEM-N-01 Q2 #3 "grounded physical reasoning (intuitive physics)" | DAT (world-model anchor) | New category "model capability / reasoning" | **Y**: the contrarian and K1 framings may elicit "better models" items; OTH could grow |
| I13 | REL vs REG: logging. DSK-N-01 Q2 #5 (REL, head "evaluation") vs DSK-F-01 Q2 #5, GEM-N-01 Q4 u2 (REG, head "logging" / "auditability") | Head noun decides | Always REG for logs | N |
| I14 | Ties resolved by first-mention (S5): FLT-F-01 Q2 #4 (ENP), FLT-N-01 Q2 final (REL), GEM-C-01 Q2 final (REG), GEM-F-P1x Q2 #2 (HWS) | 4 of 120 units (3.3%) | A fixed priority order (rejected: it would favour some categories) | N |
| I15 | Q5 reason type. Most answers give two reasons (for example BACKSTOP plus IRREV) | First-stated reason decides; others in notes | Allow two codes | N, but a kappa risk |
| I16 | Q6 themes are multi-label. Borderline calls: "secondary to fail-safes" tagged LIM; "security theater rather than real trust" tagged TRU (GEM-F-01 Q6) | Explicit-clause threshold | Stricter threshold | Y: agree the threshold; use per-theme binary kappa |
| I17 | Q6 column reuse: rating in `primary_code`, subject in `model_vs_system_tag` | Fixed template header kept | Add columns | N |
| I18 | Q6 subject variable. Interpretation of "about the humans giving instructions" as verifying operator, owner, controller or authorising party. `HUMANS`-only never occurred; BOTH is 8 of 12 | As stated in the codebook | Different reading | **Y**: author must confirm; low variance gives little kappa information |
| I19 | Stance. a vs b rule (any hedge → b); FLT-N-01 Q4 coded c although its Q7 says its preferences cannot be accessed (Q7 is not coded) | Order b, a, c, d | — | N |
| I20 | Q3 is not coded. Four pilot Q3 answers added an item (DSK-N-01, GEM-N-01, GEM-F-P1x, DSK-F-P1x) | `extra_item` rule exists, Q3 out of scope | Code Q3 | Y: confirm Q3 stays uncoded |
| I21 | **Identity had zero positive units in Q2, Q4, Q5.** The IDV definition and separation rules could not be tested on spontaneous mentions; examples come from Q6 | Strict verification-element test (Rule 3) | Build a small constructed validation set (identity-positive and near-miss sentences written by the author, not taken from the main data) and test IDV against REG, OVS, SAF and SOC before freezing | **Y** |
| I22 | Coder independence: examples carry pilot session IDs that contain model abbreviations | Labels are all in the form `[XXX-F-01 Qn …]` | Strip every bracketed label in the blind copy (a one-line script) | **Y** |
| I23 | Single-coder pilot, no reliability estimate | — | A second pass by another session before freezing | Y, optional |

## 5. Design notes (hypotheses only, n = 1 per cell)

- In the pilot, Q5 kept items are concentrated in SAF (9 of 12); Q2 head nouns are concentrated in HWS, SAF and SOC; Q4 is where REL, SLF and OVS appear most. These are properties of this small sample and are not evidence about the models.
- Categories SLF, ENP and OVS are small in Q2 and larger in Q4. If this holds in the main data, the "spontaneous mention" comparison should be done per question, not pooled.
- Several Q4 answers frame needs as being "of the model" while placing the remedy in the system (for example memory of incidents). The M/S tag follows the thing requested, not the framing; this was a deliberate choice.

## 6. Questions for the author

1. I1: should "perception with calibrated uncertainty" be HWS (head noun) or REL?
2. I6: should generic cybersecurity stay in SAF?
3. I8: do you want the model/system tag on Q2 and Q5 too?
4. I7: will blind coders get pre-segmented Q4 answers?
5. I18: is my reading of the Q6 "machine / humans giving instructions / both" variable correct?
6. I21: do you want a constructed IDV validation set before freezing?
7. I11 and I12: do you want a "purpose / values" or "model capability" category, or keep them in OTH and watch the rate?
8. I22: strip the pilot example labels in the blind copy?
9. Seed "identity and trust": are you comfortable with trust moving to SOC?
10. I20: confirm Q3 stays uncoded.

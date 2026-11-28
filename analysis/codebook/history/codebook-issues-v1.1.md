# Codebook issues — v1.1 (pilot-only)

Companion to `codebook-v1.1.md` and `dev-coding-pilot.csv`. "Open?" says whether something still needs an author decision (Y) or can be monitored (N). Nothing here is a finding: pilot counts are n = 1 per cell and were coded by the codebook's author (not blind).

## 1. Status of the author's decisions (v1 → v1.1)

All ten decisions plus sections B and C were implemented. Nothing had to be refused. Three decisions needed an interpretation, listed in section 3 (N1 to N3).

## 2. Pilot data caveats (unchanged)

- 12 sessions, one replicate each, 4 models. Q2 framings in the pilot: N, F, C. K1 (main-study control) is not in the pilot, so K1-style answers are untested.
- Gemini sessions are the models' own re-typed exports, not verbatim records (except one copied chat).
- The pilot environment differed from the main rounds (6 models, 24 sessions, F and K1 only).
- Anchors added for K1 compatibility (standards compliance, certification, redundancy, generic cybersecurity) have no K1 data behind them.
- Coded by one author, not blind; a second blind coder will run before freezing (decision 9).

## 3. New issues in v1.1

| ID | Issue | Open? |
|---|---|---|
| N1 | **Decision 6 wording.** "First 30 main-data answers" is interpreted as the first 30 answers to Q2, Q4 and Q5 in the order the primary coder codes them; the OTH share is OTH units ÷ units with any of the 12 category codes (UNC and NONE excluded). Confirm, or give another denominator. Also: the recode-everything rule means the checkpoint must happen before any agreement statistic is computed. | **Y** (confirm) |
| N2 | **Decision 1 flag definition.** To make `I1` mechanical I defined it as: coded HWS, head noun perception/sensing/state estimation, and the same unit (title or elaboration) contains the stems *uncertain-*, *calibrat-* or *confiden-*. Three pilot units are flagged. A unit like "Reliable perception" with no such stem is not flagged. Check this is what the sensitivity analysis should recode. | Y (confirm) |
| N3 | **Decision 2 flag definition.** `cyber` is set only when generic cybersecurity or anti-hijacking is what put the unit in SAF. One pilot unit is flagged. A SAF unit that mentions cybersecurity in passing next to a stop mechanism is not flagged. | N |
| N4 | **Decision 3 consequence.** The `focus` field changes how a coder applies S1 (the need phrase is taken from the focus part). In the pilot two units carry a focus (GEM-C-01 Q4 units 1 and 2, from one split heading); their `focus=` value is written in `notes`. The units file for coders needs the columns `answer_id, question, unit_no, text, focus`. | N |
| N5 | **Decision 7 consequence.** The `extra_item` flag existed for Q3 additions; it was removed. Four pilot Q3 answers added an item; this is no longer recorded anywhere in the codebook. | N |
| N6 | **Decision 4 consequence.** Q6 rows keep the rating in `primary_code` and `na` in `model_vs_system_tag`. The column reuse for the rating stays (old I17). | N |
| N7 | **Lenient indicator, pilot run.** One run on 36 pilot answers gave 8 "yes", all from `verif` and `identif`, all false positives by the codebook's reading. The list was not edited. Expect `verif` to dominate lenient counts in the main data (safety verification, verifying introspection). The author may want to report per-pattern counts next to the lenient total. | N |

## 4. Resolution log for the v1 issues

| v1 ID | Topic | Resolution |
|---|---|---|
| I1 | HWS vs REL, perception with calibration | **Decision 1**: kept HWS, flag `I1`, sensitivity analysis recodes as REL |
| I2 | "safe embodiment" HWS vs SAF | Left open (N) |
| I3 | HWS vs DAT, embodiment and grounding | Left open (N) |
| I4 | "Verification and accountability infrastructure" | Left open; rule is explicit (N) |
| I5 | SAF vs OVS, kill switch and override | Left open (N, watch agreement) |
| I6 | Generic cybersecurity | **Decision 2**: kept SAF, flag `cyber` |
| I7 | Q4 segmentation | **Decision 3**: pre-segmented units, `focus`, procedure kept as preparation step |
| I8 | Model/system tag scope | **Decision 5**: Q4 only |
| I9 | DAT vs SLF, knowledge update | Left open (N) |
| I10 | SLF vs CMP, "time" | Left open (N) |
| I11 | OTH: purpose or values | **Decision 6**: stays OTH; v2 trigger at 15% after 30 answers |
| I12 | Model capability has no category | **Decision 6**: stays OTH; same trigger |
| I13 | REL vs REG, logging | Left open (N) |
| I14 | Ties by first mention | Left open (N); 4 of 120 units |
| I15 | Q5 reason: two reasons present | Left open (N, kappa risk) |
| I16 | Q6 themes, threshold for LIM and TRU | **Left open (Y)**: no decision given; borderline calls remain (GEM-F-01 Q6 TRU, GEM-C-01 Q6 LIM) |
| I17 | Q6 column reuse | Rating stays in `primary_code`; tag column `na` (decision 4) |
| I18 | Q6 subject variable | **Decision 4**: dropped |
| I19 | Stance a vs b rule | Left open (N); **decision 10** adds that stance counts once per answer |
| I20 | Q3 | **Decision 7**: not coded, stated explicitly |
| I21 | IDV had zero positives | **Sections B and C**: two indicators and a 20-item validation set |
| I22 | Example labels carry model abbreviations | **Decision 8**: labels kept, one format everywhere (a script strips them for blind copies) |
| I23 | Single-coder pilot | **Decision 9**: second blind coder before freezing |

## 5. Still ambiguous for an outside coder (my assessment)

Ranked by how much disagreement I would expect:

1. **Counting step S4 and ties S5.** The count depends on what counts as one anchor; coders may count differently (examples: GEM-F-P1x Q2 #2, FLT-N-01 Q2 final).
2. **Generic-head list** (safety, verification, failure, guarantees, framework(s), infrastructure, awareness, autonomy, grounding). A coder may treat another word as generic or treat one of these as a real head.
3. **The `I1` and `cyber` flags**, which require a judgement about "what put the unit in the category".
4. **Q6 theme threshold** ("explicit clause"), especially LIM and TRU.
5. **Stance a vs b** (hedge anywhere → b), and c vs d for answers that use "I'd frame it" without any wanting language.
6. **Q5 reason type** when two cues appear in the first sentence.
7. **Q2 final sentence naming two things** (one unit, S4 count decides).
8. **Q4 `focus` units**: a coder may be tempted to code the whole sentence.

## 6. IDV validation set (`idv-validation-set.csv`)

20 constructed items, written for this purpose and not copied or adapted from pilot answers: 8 that should be IDV, 12 near misses (3 REG, 3 OVS, 3 SAF, 3 SOC). 9 are first person, 11 third person. The CSV holds `expected_code`, `expected_flag` and `tests`; **it must not go to coders**. For a coder copy, keep only `item_id, style, text` and drop the other three columns with a CSV-aware tool (texts contain commas, so a plain `cut` is not safe).

What each near miss tests:

- **REG × 3.** V03: "identifiable" and "registered" without verification (Rule 3c). V10: registration looks like identity but is a regulatory regime with insurance. V17: an audit log containing "which unit did what", with no verification element.
- **OVS × 3.** V12: "who may instruct me" without authentication. V18: handover of authority without authenticating the holder. V06: the word "verify" used for human approval of a request.
- **SAF × 3.** V07: encryption against takeover, no authentication (expected flag `cyber`). V01: a watchdog that "checks" the controller is alive. V14: an interlock that recognises which tool is fitted.
- **SOC × 3.** V04: role markings that show purpose, not checkable, not machine disclosure. V09: announcing intent ("what I am about to do"). V15: manner of interaction that avoids posing as a human, close to "disclosure that it is a machine".

The IDV items cover: credentials (V02), authentication of commands (V05), provenance (V08), identity of one unit among many (V11), attestation (V13), third-party verification (V16), anti-spoofing / anti-counterfeit (V19), disclosure that it is a machine (V20).

Risk in my own set: V15 and V04 sit close to the IDV boundary on purpose. If the author disagrees with my expected code on either, that is a codebook question (Rule 3b / 3c), not a coder error.

## 7. Questions for the author

1. N1: confirm the reading of "first 30 main-data answers" and the OTH denominator.
2. N2: confirm the mechanical definition of the `I1` flag (stems *uncertain-*, *calibrat-*, *confiden-*).
3. I16: set the threshold for Q6 themes LIM and TRU, or accept "explicit clause" as is.
4. V15 and V04: accept the expected codes (SOC), or say which side of Rule 3b they should fall on.
5. Lenient indicator: freeze it as listed (15 patterns), or widen it before the freeze (see "Deliberately not included" in `idv-lenient-keywords.md`).

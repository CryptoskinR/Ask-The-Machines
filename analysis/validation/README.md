# validation/: two test runs of the codebook

Purpose: find out whether the codebook is clear to a coder who did not write it. Pilot data and constructed items only; **no main-round data was used**.

## Set-up (both runs)

- Coder: Mistral, free web chat, **Thinking mode**. The app offered no model choice and did not display a version. A fresh chat per run, with memory, web search and agents off. The coder returned the CSV as an inline block, which the author copied into a file (the file in this folder is the author's own copy).
- The coder received only the three files in `coder-input/` (units, coder edition of the codebook, instructions adapted to the file format). Model names, formatting and one training-date remark were removed from the units. The key (`key.csv`) was kept from the coder.
- Units: Q2 items (rank 1 to 5 and the final sentence), Q4 need-statements (pre-segmented, see `../unit-preparation.md`), Q5 answers, Q6 answers (run 1 only), and 20 constructed identity items mixed in as Q2 rows.
- Dates were not logged. Theme separators in the coder's Q6 notes were `;` instead of the requested `|` in run 1; the tools accept both.

## Run 1: codebook v1.1 (152 units)

- Structure valid. Pilot units: 119 / 120 category agreement (kappa 0.991). Q4 tag 31 / 36, stance 11 / 12, Q5 reason 10 / 12, Q6 rating 12 / 12, Q6 theme overlap 0.89.
- 57 of the 120 pilot units appear (in part) as quoted examples in the coder edition; all 57 agreed. The 63 that do not: 62 agreed.
- Identity items: 18 / 20; recall 8 / 8; **two false positives**, V04 (role markings) and V15 (not posing as a colleague), both expected SOC. The codebook itself was inconsistent: rule 3b counted disclosure of being a machine as identity, while the test inside the identity entry required a verification element.
- Resulting change (v1.2): disclosure of being a machine, role markings, and manner of interaction are SOC; V04, V15 and the former V20 became worked examples and were replaced by V21 to V23; clarifications for the model-side / system-side tag, stance and SAF versus OVS.

## Run 2: codebook v1.2 (68 units: Q4, Q5, 20 identity items)

- Structure valid except one Q5 row without the requested `reason=` note (B038).
- Identity items: **20 / 20, recall 8 / 8, 0 false positives**, including the three new items V21 to V23. The 17 items kept from run 1 received the same codes as in run 1.
- Q4 category 33 / 36, Q5 category 12 / 12, Q5 reason 11 / 12 (one omitted), Q4 tag 36 / 36, stance 12 / 12.
- Of the 48 Q4 and Q5 units coded in both runs, the coder changed its code on 2 (DSK-F-P1x u1 OVS to SAF, DSK-C-01 u5 SOC to DAT) and its model/system tag on 5. This is a rough measure of run-to-run noise in the coder.

## Three remaining disagreements (run 2) and what they mean

1. **MIM-F-01 Q4 unit 5 (OVS expected, coded SAF).** Our unit preparation cut the unit at "a reliable 'off switch' …" and dropped the lead-in words "human override" that stand before the dash in the source answer. The coder never saw the head phrase. This is an error in unit preparation, not in the coder. Rule added to `../unit-preparation.md`: a unit starts at its lead-in head phrase.
2. **DSK-F-P1x Q4 unit 1 (OVS expected, coded SAF).** The coder agreed with the author in run 1 and moved after the v1.2 worked example for a unit with an off switch and a chain of responsibility. Possible side effect of that example on "stop" wording. Left as is; watched in the main coding (SAF versus OVS confusion).
3. **DSK-C-01 Q4 unit 5 (SOC expected, coded DAT).** The coder agreed in run 1. No clear cause; counted as coder noise.

## Limits of these runs

- Agreement is measured against the author's development coding, which is not ground truth.
- The pilot units shaped the codebook, and about half of them are quoted in it.
- The validation set was coded twice by the same coder family and is now a development set.
- The clarifications to the model-side / system-side tag, stance and Q5 reason were written to fix the disagreements seen in run 1 on these same units, so their improvement in run 2 says little about new data. These variables are reported as exploratory in the analysis.
- One coder, one chat per run.

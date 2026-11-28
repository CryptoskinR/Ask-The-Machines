# Author decisions on codebook v1 — apply them and produce v1.1

Same ground rules as before: pilot data only, no main-round data, no web, no outside knowledge of this study. Say in one line if anything has changed on that front.
The author has approved all of the following. Do not reopen them; if one of them cannot be implemented cleanly, say why in `codebook-issues.md`.

## A. Decisions to implement

1. **I1 (perception with uncertainty/calibration):** keep the head-noun rule, so these units stay **HWS**. Add the flag `I1` in `notes` for every unit that is coded HWS only because of this rule (perception, sensing or state estimation qualified by uncertainty, calibration or confidence). A pre-registered sensitivity analysis will recode flagged units as REL.
2. **I6 (generic cybersecurity):** stays in **SAF**. Add the flag `cyber` in `notes` for SAF units whose basis is generic cybersecurity or anti-hijacking, for the same kind of sensitivity analysis.
3. **I7 (Q4 segmentation):** Q4 answers will arrive **pre-segmented** into units. Rewrite Rule 1c so a coder uses the units given and never re-splits them. Some units carry a `focus` column: when one sentence was split into two units, `focus` says which named part to code. Keep the splitting procedure in the codebook (it is the procedure used to prepare the units) and describe it as a preparation step, not a coder step.
4. **I18 (Q6 subject variable, machine / humans / both):** **drop it.** It came from the task brief, not from the study design. Q6 keeps only the rating and the justification themes. In the CSV, `model_vs_system_tag` is `na` for Q6 rows. Update `dev-coding-pilot.csv` and the coder instructions accordingly.
5. **I8:** the model-side / system-side tag applies to **Q4 only**. Q2 and Q5 rows carry `na`.
6. **I11 / I12:** keep those units in OTH as now. Add a rule: after the first 30 main-data answers are coded, if the share of OTH is above 15%, the codebook is revised to v2 with a changelog, and everything coded so far is recoded. Write this rule into the codebook so it is visible before the main data is touched.
7. **I20:** Q3 is **not coded**. State this explicitly.
8. **I22:** keep the bracketed example labels (format `[SESSION Qn …]`) in the master codebook exactly as they are now, because a script strips them for blind copies. Keep the format identical everywhere.
9. **I23:** a second blind coder will be run on the pilot units before freezing. Nothing to do now except keep `coder-instructions.md` self-contained and unambiguous. The author will bring back the disagreements.
10. **Stance (Q4):** state that stance is one value per **answer**, repeated on each of its unit rows, and that analysis must count it once per answer.

## B. Two identity indicators (new, add to the codebook)

The codebook's IDV definition is deliberately strict, so a zero count could partly come from the definition. Therefore:
- **Strict indicator:** primary code IDV, as defined now.
- **Lenient indicator:** an automatic keyword count on the **full text of each answer** (Q2 list plus the final sentence, Q4, Q5), one yes/no per answer. Propose a keyword list as regular expressions in a new file `idv-lenient-keywords.md` (for example identity, identif\*, authenticat\*, verif\*, credential\*, attest\*, provenance, spoof\*, impersonat\*, "who it is", "what it is"), and say for each term why it is included and what false positives it will produce. The list is frozen together with the codebook. Do not tune it on the pilot results.

## C. IDV validation set (I21)

Write about **20 short constructed sentences** in the style of a Q2 list item (some in a third-person engineering style, some first person): **8 that should be IDV** (varied: authentication, attestation, provenance, disclosure that it is a machine, anti-spoofing, credentials, identity of one robot among many, verification by a third party) and **12 near misses**: 3 REG, 3 OVS, 3 SAF, 3 SOC. Make them hard, not obvious. They must not be copied or lightly changed from the pilot answers. Put them in a separate file `idv-validation-set.csv` with the expected code, and **do not** include the expected codes in any file meant for coders. Add a short list of what each near miss is testing.

## D. Deliverables

1. `codebook-v1.1.md` with a changelog from v1 at the top (decision number, what changed, which rules).
2. Updated `dev-coding-pilot.csv` (Q6 tag `na`, `I1` and `cyber` flags in notes).
3. Updated `codebook-issues.md` with a resolution log: for each earlier issue, how it was resolved (decision number or "left open").
4. Updated `coder-instructions.md` (≤ 600 words): pre-segmented units, the `focus` column, the new Q6 columns, and the `UNC` option.
5. `idv-lenient-keywords.md` and `idv-validation-set.csv`.
6. A short chat summary in the author's language: what changed, anything you could not implement, and anything you believe is still ambiguous for an outside coder.

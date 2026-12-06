# HSE RR1214: extraction notes (2026-11-28)

Status: first extraction by Claude, **not yet checked by the author**. Units are in `hse-rr1214-units.csv`; statements considered and left out are in `hse-rr1214-not-extracted.csv`. Scope and rules: `hse-rr1214-scope.md`. Page numbers are the page numbers printed in the report.

## What was done

- Read every in-scope section of the report, in document order, against the scope file.
- One unit per stated need, requirement, gap or recommendation (Rule 1c of the codebook). Each unit is a verbatim quote of at most 25 words (checked by script against the text) or, where the need is spread over a long passage, a short paraphrase (`kind` column).
- A sentence that names several needs of different categories is split into units that share the same quote, with the part to code in `focus` (5 units).
- A need that is stated again elsewhere is one unit, at its first mention in the report, with every other place listed in `other_locations` (restatement counts once). A later restatement is also merged when it only recommends what an earlier finding states (for example a recommendation in 5.1.3 for guidance that a finding in 3.3.3 or 4.2 asks for).
- The naming rule of the scope file (robots, cobots, AMRs, driverless vehicles, autonomous systems, AI or ML, human interaction with these) was applied only to Key Messages, Executive Summary and sections 5 and 6. Statements that failed it are listed as not extracted.

## Numbers

145 units: 132 quotes and 13 paraphrases; 61 units have one or more further locations; 50 statements or passages are listed as not extracted (about 18 of them risk or concern descriptions).

## Judgment calls the author should look at first

1. **Risk-only statements are not units.** Passages that only describe a risk or concern ("AMRs can cause cuts, bruises and fractures", the concern lists in 2.5.4 and 2.5.7) state no need, requirement, gap or recommendation, so they are not extracted. This is a reading of the definition in `external-sources-criteria.md`; it also narrows the wording "risk and concern statements only" for 2.5 in the scope file. If the author wants risk statements as units, they are all in the not-extracted file.
2. **Merging restatements.** 61 units carry further locations. Where a finding and a later recommendation were treated as one need, they may differ in emphasis (for example the UKCA units, the cobot end-user guidance units).
3. **Borderline inclusions**, marked in `note`: 2.4.5 (responsibility agreement, an implied need), 2.5.4 (driving on a public road, an open question), 4.2.7 (detection technology judged premature).
4. **Sub-lists on cybersecurity and IIoT** inside in-scope sections are kept (scope rule), so some units are about cybersecurity rather than robots as such.
5. **Anchoring.** The merged units keep the wording of their first mention in document order, except the acceptable-risk unit, whose clearest wording is in 7.3.5 (first raised in 7.3.3).

## Spot check (done by the author, 2026-11-29)

The author checked a random 20% of the units against the PDF (seed 20261128, 29 of 145 units, drawn with Python `random.Random(20261128).sample` from the sorted unit IDs). Result, per unit in `hse-rr1214-spotcheck.csv`:

- Text matches the PDF: 29 of 29. States a need, requirement, gap or recommendation: 29 of 29, with two remarks (below).
- Page correct: 28 of 29. HSE-030 was located in 3.2.3 (p.38), where a similar sentence with different wording stands; its exact words are in 3.3.3 on p.41. Page corrected.
- HSE-025: the PDF does not state the developer need explicitly; the unit was reworded to keep to the text.
- HSE-101: stresses a requirement rather than stating a gap; kept and marked borderline in its note.

Script check after the finding: for all 132 quotes the exact text was searched in the whole report. HSE-031 had the same page fault as HSE-030 (p.39 corrected to 41). HSE-052 and HSE-054 also occur in appendix G (pp.173, 175, out of scope); the in-scope place (3.5.2, p.45) is the one recorded. HSE-028 was reworded like HSE-025 (it had an inferred need). IDs were not changed, so HSE-030 and HSE-031 are no longer in strict document order.

Section 2.10.3 introduces its list as AI risks "that need to be addressed"; its seven items are units on that basis, although several describe a risk.

The remaining 116 units were not hand-checked; the 20% sample found no wrong text and one wrong page (now fixed, plus its twin), so the rest are treated as unchecked but consistent with the script checks above.

## Corrections after the extraction

**2026-11-30, before any coding.** Building units from this file showed that the `focus` of two units was not a verbatim part of their `text` (HSE-018 "improved regulations", text "the need for improved infrastructure and regulations"; HSE-080 "the use of open-source code in autonomous machinery development", text ending at "open-source code"). The focus labels had been typed by hand and, unlike Q4, were never checked by script. Corrected to "regulations" and "the use of open-source code"; the original values are kept in each unit's `note`. All 145 rows were checked: these were the only two. No `text` changed. A test (`tools/tests/test_hse_units.py`) now checks the file: unique ids, quotes of at most 25 words, every focus a verbatim part of its text.

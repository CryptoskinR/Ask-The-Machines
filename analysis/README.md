# analysis/

> **Status (version 1.0.0):** codebook v1.2 frozen (see `FREEZE.md`). Blind coding of the main sessions by two AI coders is finished (`coding/`) and the planned analysis has been run (`results/`). The tables are counts and shares of what two AI coders and two judges gave about what the models said; they are not findings about what physical AI needs. Limits: `../protocol/limitations.md`.

This folder holds the instrument that will be used to code the main sessions (`round-1`, `round-2`), the evidence that it was tested before use, and the plan for the analysis. It is added after data collection and before any coding of the main data.

```
analysis/
├── README.md                   # this file
├── FREEZE.md                   # what is frozen, checksums, how open points were closed
├── analysis-plan.md            # what will be computed and reported, set down before coding
├── unit-preparation.md         # how answers become blind units (procedure for the main data, incl. the HSE units, D1)
├── prep/
│   ├── redaction-rules.csv         # names, flags and replacements applied to every blind row (incl. the HSE rules)
│   ├── q4-segmentation-method.md   # how the 24 Q4 answers were cut into 88 units, and the 20% check
│   └── q4-segmentation.sha256      # seal of the (private) segmentation file, with the sample seed
├── external-sources-criteria.md # how industry documents are chosen (committed before any search), with the Deviation log
├── external-sources/
│   ├── search-log-2026-11-28.md      # queries, ranks and verdicts of the search run
│   ├── hse-rr1214-scope.md           # the one accepted document, and the sections units are taken from
│   ├── hse-rr1214-units.csv          # extracted units (145; 20% hand-checked)
│   ├── hse-rr1214-spotcheck.csv      # the author's 20% check of the units, with actions taken
│   ├── hse-rr1214-not-extracted.csv  # statements considered and left out, with reasons
│   └── hse-rr1214-extraction-notes.md # method, judgment calls and the 20% spot-check sample
├── coding/
│   ├── coder-instructions_CODER.md   # instructions for the coders of the main data (the master instructions stay frozen)
│   ├── procedure.md                  # how the main coding is run (decision D4): coders, files, steps, what is committed
│   ├── coding-log.csv                # one line per coding attempt
│   └── checkpoint-result.md          # the OTH checkpoint: result and the deviation from the planned order
├── results/                    # the eight aggregated result tables, with a README
├── unblinded/                  # key, seed, segmentation and lenient sheets, released after all coding and judgments (README inside)
├── codebook/
│   ├── codebook-v1.2.md              # master codebook (12 codes, numbered rules, examples with labels)
│   ├── codebook-v1.2_CODER.md        # coder edition: same rules and categories, no changelog/pilot results/labels
│   ├── coder-instructions.md         # prompt and output format for a blind coder
│   ├── idv-lenient-keywords.md       # frozen keyword list for the lenient identity indicator
│   ├── idv-validation-set.csv        # 20 constructed items with expected codes (a development set now)
│   ├── dev-coding-pilot.csv          # the author's coding of the pilot units (not ground truth)
│   ├── codebook-issues.md            # boundary decisions and resolution log
│   ├── checksums.sha256
│   └── history/                      # v1, v1.1, earlier issue logs, author decisions, brief to the clean session
└── validation/
    ├── README.md                     # results and caveats of the two test runs
    ├── run-1-codebook-v1.1/          # coder input, coder output, key, scoring log
    └── run-2-codebook-v1.2/
```

## How the codebook was made

- Built by a **separate, fresh Claude session** (different account, no memory of this study) from the **pilot-1** data only (12 sessions, Q2 to Q7). The brief it received is `codebook/history/clean-session-brief.md`.
- The author took the open decisions (`history/author-decisions-v1.1.md`, `history/author-decisions-v1.2.md`). The project's Claude assistant had already read all 24 main sessions when it advised on them; see "Disclosures".
- A second coder, a model from a company that was not a respondent, coded the pilot units and 20 constructed identity items twice, once per codebook version.

## What the two test runs show (clarity, not reliability)

| | Run 1 (v1.1) | Run 2 (v1.2) |
|---|---|---|
| Units coded | 152 | 68 |
| Pilot units, category agreement with the author's coding | 119 / 120 | 45 / 48 (Q4 33 / 36, Q5 12 / 12) |
| Identity validation items, exact match | 18 / 20 | 20 / 20 |
| Identity items: recall; false positives | 8 of 8; 2 | 8 of 8; 0 |
| Q4 model-side / system-side tag | 31 / 36 | 36 / 36 |

These numbers are **not** a reliability estimate. The author's coding is not ground truth, the pilot units shaped the codebook, about half of the pilot units appear as quoted examples in it, and the validation set was seen twice (it is now a development set). Details and the three remaining disagreements are in `validation/README.md`.

## Disclosures

1. **Claude read the main data before the codebook existed.** The project's Claude assistant read all 24 main sessions to prepare the analysis and ran an unblinded, keyword-based exploratory tally. None of it is reported as a finding and none of it went into the codebook, which was written by a different session from pilot data only. Two decisions (I1, I6) concern wording that is frequent in the main data; the author was told that the advice there was not neutral, and both have pre-registered sensitivity analyses (`analysis-plan.md`).
2. **Claude is also a respondent** (Claude Sonnet 5.5, four sessions) and has helped with protocol design and the analysis set-up.
3. **Unit preparation is not independent.** The validation units were cut and shuffled by Claude after it had seen the author's list of units (`unit-preparation.md`).
4. **The identity question (Q6) is leading by design**, to measure induced response against spontaneous mention in Q2 and Q4.
5. **A test run on the real data.** On 2026-11-29 Claude ran the new preparation tools on the 24 main sessions as a functional test (answers, a build with a mechanical draft of the Q4 segmentation, the lenient count) and saw the totals. The outputs were not kept or committed and no number from them is used; the units and the count are produced again from the committed tools (`tools/README-prep.md`).
6. **Tools in the author's checks.** On 2026-11-29 the author checked a random 20% of the Q4 segmentation. To read the English answers the author used machine translation (Google Translate) and a general-purpose AI assistant (GPT). In one row of the check sheet, remarks that described units of another answer were present (text from such a tool); the author checked that answer again, confirmed its units, and the record was corrected. The verdicts are the author's. The check changed nothing in the segmentation.
7. **Claude is also a coder.** Claude Sonnet 5.5 is one of the two coders of the main data, besides being a respondent and the project assistant. It ran in a separate account from the assistant, in incognito mode with memory off, in a new chat for every batch (`coding/coding-log.csv`). That keeps it apart from the assistant's conversation; it does not make it a different model (`protocol/limitations.md`, item 20).
8. **No human coder.** The author's planned 20% sample was dropped before any analysis, with reasons in the amendment of 2026-12-09 (`analysis-plan.md`); see `protocol/limitations.md`, item 19.
9. **Tools in the author's blind judgments.** On 2026-12-09, in one sitting of about 09:30 to 09:45 (the clock of the author's computer), the author gave the yes/no judgments of the lenient identity indicator (10 answers and 10 units, decision D7). He read the English texts directly and, for some of them, checked his reading with Google Translate (the translator in the Google search of a browser). The other rules of D7 applied: no chat assistant, no other person, no coder output, no key.
10. **Second judge.** After decision D9 was recorded in the repository, one person who knew nothing of the study gave the yes/no judgments on the same 20 items (10 answers and 10 units), on freshly written blind sheets that did not hold the author's judgments. The judge read the English texts through Google Translate, throughout, and took about 25 minutes. The author did not discuss the items with the judge before the judgments were in. The two judges' answers are reported side by side and the disagreements are not resolved (D9).

## Check the files

```
cd analysis/codebook
sha256sum -c checksums.sha256
cd ../..
python tools/check_coder_output.py analysis/validation/run-2-codebook-v1.2/coder-output_mistral-web-free-thinking.csv \
    analysis/validation/run-2-codebook-v1.2/coder-input/answers_to_code_RERUN_BLIND.csv
python tools/score_coder_vs_dev.py analysis/validation/run-2-codebook-v1.2/coder-output_mistral-web-free-thinking.csv \
    analysis/codebook/dev-coding-pilot.csv analysis/validation/run-2-codebook-v1.2/idv-validation-set_as-used.csv \
    analysis/validation/run-2-codebook-v1.2/key.csv
```

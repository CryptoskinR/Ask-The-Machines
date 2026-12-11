# analysis/unblinded/

Files that were private (`_private/`) until all coders had finished and all judgments were in. They are released with version 1.0.0 so that anyone can check the blind build and run the analysis again. They are copied as they were, with one exception described under "Provenance of the blind build"; the files listed under "Not released" are the only ones left out.

| folder or file | what it is |
|---|---|
| `prep/build/key.csv` | the key: which session, question and unit each blind `answer_id` is |
| `prep/build/run.json` | the record of the blind build, with the seed of the shuffle |
| `prep/answers.csv` | the cleaned answers (Q2, Q4, Q5, Q6) with model and condition of each session |
| `prep/q4-segmentation.csv`, `prep/q4-segmentation-notes.csv` | the segmentation of the 24 Q4 answers into 88 units, with the author's notes (the hash of the segmentation is sealed in `../prep/q4-segmentation.sha256`) |
| `prep/q4-check-sample-result.csv` | the result of the author's 20% check of that segmentation |
| `prep/prep-report.txt` | the report of the answer preparation |
| `prep/build/` (other files) | the checks, the redaction log, the redaction candidates and the preparation log |
| `prep/lenient/` | the files of `tools/idv_lenient_count.py`, with the author's two filled blind sheets (`lenient-hits_BLIND.csv`, `lenient-unit-hits_BLIND.csv`) |
| `prep/lenient-judge2/` | the same files with the second judge's two filled blind sheets (decision D9) |

Not released: the files of the author's 20% sample (drawn under decision D3, never coded or opened; decision D5, `../analysis-plan.md`); `q4-check-sample.xlsx`, a working spreadsheet of the author's Q4 check (the check itself is described in `../prep/q4-segmentation-method.md`); and the copy of `units_BLIND.csv` in `prep/build/`, which is the same file as `../coding/units_BLIND.csv`.

## Checks

The key must have the hash that was sealed before any coding. In PowerShell:

    Get-FileHash analysis/unblinded/prep/build/key.csv -Algorithm SHA256

or `sha256sum analysis/unblinded/prep/build/key.csv`. The result must equal the line "key.csv sha256" in `../coding/build-seal.txt`. In the same way `../coding/units_BLIND.csv` must equal the line "units_BLIND.csv sha256". The Q4 segmentation file is sealed in `../prep/q4-segmentation.sha256`.

## Provenance of the blind build

`prep/build/run.json` records the hashes of what the build used: `answers_csv_sha256` (`prep/answers.csv`), `rules_sha256` (`../prep/redaction-rules.csv`), `segmentation_sha256` (`prep/q4-segmentation.csv`), `hse_sha256` (`../external-sources/hse-rr1214-units.csv`) and the two build tools (`tools/prep_lib.py`, `tools/prep_units.py`). All of them match the files in this repository. The three file paths in it are relative to the repository root: the folder prefix of the author's computer was removed from them before release, and nothing else in the file was changed (the seed and all hashes are untouched).

The sentences in `../coding/build-seal.txt` and `../prep/q4-segmentation.sha256` that say the key and the segmentation stay private were true when the seals were written; both files are public since version 1.0.0.

## Run the analysis again

From the repository root (a new folder `rerun/` is written; delete it afterwards):

    python tools/run_analysis.py --units analysis/coding/units_BLIND.csv --key analysis/unblinded/prep/build/key.csv --answers analysis/unblinded/prep/answers.csv --lenient analysis/unblinded/prep/lenient --judge2 analysis/unblinded/prep/lenient-judge2 --out rerun

Then compare the eight tables with the published ones, for example `git diff --no-index analysis/results rerun` (only the eight tables of `analysis/results/` have to be equal; `rerun/` also holds files that are not published, such as `summary.txt`).

What the files mean for the blindness: the coders and the judges worked on `analysis/coding/units_BLIND.csv` and on blind sheets that name no model, source or session. The key is released only now.

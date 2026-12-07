# Unit preparation and the lenient identity count: how to run the tools

Procedure: `analysis/unit-preparation.md`. These tools do the mechanical parts. Q4 segmentation is judgment and stays manual (see step 3 below). Standard library only, Python 3.8 or later. Code license: MIT.

Everything private goes to `_private/prep/` (git-ignored), because those files name the models: `answers.csv`, the key, the redaction log, the seed.

## Order of work

```
# 1. Read the 24 sessions, write the cleaned answers to Q2, Q4, Q5, Q6 (96 answers)
python tools/prep_answers.py

# 2. Q4 segmentation (judgment, not a script). A draft to start from is optional; the segmentation lives in _private/prep/q4-segmentation.csv
python tools/prep_units.py template-q4
python tools/prep_units.py seal-q4                            # fix its content: SHA-256 and sample seed to analysis/prep/q4-segmentation.sha256
python tools/prep_units.py q4-sample --seed auto              # the author's 20% check (5 of 24 answers), seed taken from the hash

# 3. Build the blind units (Q2, Q5, Q6 automatic; Q4 from the segmentation), the key and the logs
python tools/prep_units.py build --seed 20261201 --hse        # --hse adds the 145 external units (425 rows); --skip-q4 gives a partial build
python tools/prep_units.py check                              # re-run the checks on files on disk

# 4. Review _private/prep/build/redaction-candidates.csv and prep-log.csv; add a rule for anything that must go; build again

# 5. The lenient identity count and the author's blind judgment sheet
python tools/idv_lenient_count.py --key _private/prep/build/key.csv --units _private/prep/build/units_BLIND.csv   # --units: also per unit, with the HSE units (D2)

# 6. Coder batches and the author's 20% sample (D3); the sample needs the key, so the author runs it
python tools/make_coder_batches.py batches --units _private/prep/build/units_BLIND.csv --out _private/coding
python tools/make_coder_batches.py sample  --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv --out _private/coding
python tools/make_coder_batches.py check   --units _private/prep/build/units_BLIND.csv --out _private/coding
python tools/make_coder_batches.py package --units _private/prep/build/units_BLIND.csv --out _private/coding   # one folder per batch for the coders + PROMPT.txt
python tools/make_coder_batches.py seal    --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv --out _private/coding   # commit analysis/coding/{units_BLIND.csv,batches.csv,build-seal.txt}

# 7. While coding (decision D4, analysis/coding/procedure.md)
python tools/check_coder_output.py analysis/coding/outputs/claude_batch-01.csv _private/coding/batch-01_BLIND.csv
python tools/oth_checkpoint.py prefix  --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv --batches _private/coding
python tools/oth_checkpoint.py compute --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv --coder claude analysis/coding/outputs/claude_batch-01.csv ... --coder mistral analysis/coding/outputs/mistral_batch-01.csv ...

# Tests (synthetic sessions only)
python -m unittest discover -s tools/tests -v
```

`build` refuses a segmentation that no longer matches its seal (`--ignore-seal` overrides; log why). Rules and numbers of the Q4 segmentation: `analysis/prep/q4-segmentation-method.md`.

The seed in step 3 is a real choice: record it, keep it private (with the seed and the code anyone can rebuild the key), publish it with the key after all coders have finished.

## What each tool does

**`prep_answers.py`** finds the sessions of `round-1` and `round-2` (the derived `view/` Markdown where there is one, else the raw Markdown chat), names each user turn by the first words of its prompt (R, Q1, Q2, Q3, Q4, Q5, Q6, Q7), takes the one assistant message that follows it, and checks the shape (eight turns in this order, one answer each, the F prompt in F sessions and the K1 prompt in K1 sessions). App notices are skipped. The only changes to an answer: the per-answer timing line that the derived views add is removed, escaped Markdown characters (`1\.`, `\*\*`) are unescaped, spaces are normalised. It writes `answers.csv` (with the hash of each source file) and `prep-report.txt`, and exits 1 on any problem.

**`prep_units.py build`** makes the units of `analysis/unit-preparation.md`:

- **Q2:** items 1 to 5 (rank 1 to 5) and the sentence after the list (rank `final`). An item is a numbered line (1. to 5., in order) up to its first blank line; the final sentence is the text after item 5. A preface before item 1 is not a unit (noted in `prep-log.csv`). Any other shape (not five items, no final sentence) stops the build and names the answer.
- **Q4:** from `q4-segmentation.csv` (columns `session_id, unit_no, focus, text`, optional `occurrence`). Each `text` must be a verbatim span of the answer after markup removal, in order, not overlapping; `focus` must be a verbatim part of `text`. A unit starts at its lead-in head phrase.
- **Q5, Q6:** the whole answer, one unit.
- **Markup** (bold, headings, bullets) is removed; line breaks stay.
- **External units (`--hse [FILE]`):** the units of `analysis/external-sources/hse-rr1214-units.csv` join the same build (decision D1 in `analysis/unit-preparation.md`): one shuffle, one key, one answer id per unit, question label `Q4`, session id in the key = the unit id. Only `unit_id`, `text` and `focus` are read. An invalid file (bad or duplicate ids, a `focus` that is not a verbatim part of its text) stops the build. `check --hse` verifies the count. Without `--hse` the checks say that no external units are in the build.
- **Redaction** by the rules in `analysis/prep/redaction-rules.csv`: respondent model names and identifiers, their vendors and the agent harness are replaced by `(model)`, `(company)`, `(harness)` (kind `name`); a date inside a sentence about training, knowledge or versions becomes `(date)`; other model or company names, "developed by" remarks, version-like tokens and dates elsewhere are not replaced but listed in `redaction-candidates.csv` (kind `flag`) for the author to decide. Each replacement is logged (`redaction-log.csv`: where, rule, what, why). To redact more, add a rule to the file and build again.
- **IDs and order:** random `answer_id` (M plus three digits), answers shuffled with the seed, units of one answer together in order. `key.csv` maps `answer_id, unit_no` to session and question.
- **Output:** `units_BLIND.csv` with the columns of the validation file (`answer_id, question, unit_no, rank_if_any, focus, unit_text, full_answer_for_Q4_stance`), `key.csv`, the logs, `run.json` (seed, hashes of the inputs and of the tools) and `checks.txt`.
- **Checks** (step 7 of the procedure): rows per question (Q2 24 x 6, Q5 24, Q6 24, Q4 every answer segmented); every unit a verbatim span of the redacted answer; key and blind file agree row by row; units of one answer together; no empty text; no markup left; no model, vendor, harness or session name left, tested twice (the rules, and a separate name grep); Q2 ranks 1 to 5 then `final`; the stance column filled for Q4 rows only. Exit code 1 if any fails.

**`make_coder_batches.py`** (decision D3) works on `units_BLIND.csv`: `batches` cuts it at answer boundaries into batches of at most 70 rows (about 61 for 425 rows) with a manifest of counts and hashes, `sample` draws the author's 20% of the answers in five strata with a seed taken from the hash of the file (it needs the key), and `check` verifies that nothing is lost, duplicated or split. Output folder: `_private/coding` (private until coding is finished).

**`make_coder_batches.py package`** builds, for each batch and for the author's sample, a folder with the three files a coder receives (the batch, the coder edition of the codebook checked against its frozen hash with line endings normalised, and the coder instructions of the main coding) and one `PROMPT.txt`. **`seal`** writes `analysis/coding/build-seal.txt` (hashes of the units file, of the private key file and of the batch list) and copies the units file and the batch list next to it for committing; it refuses to run twice without `--force`. **`requote_coder_output.py raw.csv repaired.csv`** repairs only the quoting of a coder's CSV when `text_short` or `notes` has unquoted commas (the row then has more than nine fields and every later column is shifted). It reads each such row in the one way that makes it valid, joins the fields back with the commas they had, writes nothing and names the row (ids only) if a row can be read in no or in several ways, and never changes a value. Keep the raw file, log the repair, then run `check_coder_output.py` on the repaired file.

**`oth_checkpoint.py`** (decision D4) finds the batches that hold the first 30 model answers (`prefix`) and computes the OTH share of each coder on them (`compute`); it needs the key, prints counts only, and says that the checkpoint fires if any coder is above 15%.

**`idv_lenient_count.py`** applies the 15 frozen patterns to the full text of each Q2, Q4 and Q5 answer (Q6 excluded), markdown symbols removed, case-insensitive, and gives a yes or no per answer. The patterns are read from the machine-readable block of `analysis/codebook/idv-lenient-keywords.md`; the tool checks that the block and the table of that file agree and that the file's hash is the frozen one. It runs on the cleaned but **not redacted** answers, so the count does not depend on redaction. With `--key` it writes `lenient-hits_BLIND.csv`: one row per answer with a hit, the `answer_id` only, each hit in context (redacted with the same rules as the units) and empty `judgment` and `comment` columns for the author's blind judgment. Per-pattern counts (`lenient-pattern-counts.csv`) show which patterns produce the false positives. The summary by model and condition names the models, so it stays private until coding is finished. **`--units units_BLIND.csv`** (needs `--key`; decision D2) applies the same patterns to every Q2, Q4 and Q5 unit of the blind build, model units and external (HSE) units together, since the external units have no answers: it writes `lenient-by-unit.csv`, `lenient-unit-pattern-counts.csv`, the unit part of the summary and `lenient-unit-hits_BLIND.csv` (one row per unit with a hit, `answer_id` only, no group) for the author's blind judgment. It checks that no redaction replacement matches a pattern. Rates per unit and per answer are never compared with each other.

## Not done by these tools

- The Q4 segmentation itself (judgment). It was cut by Claude (`analysis/prep/q4-segmentation-method.md`) and is checked by the author on a random 20%.
- Batches of about 60 to 70 units for the coders, the author's 20% sample of units, and the coder-edition files.
- Joining the IDV-coded units into the author's blind judgment sheet (it needs the coded files, so it belongs after step 5 of the plan).

## Decided: what the coders receive

Q2 goes to the coders as unit rows with a rank (1 to 5 and `final`), as the validation files did; Q5 and Q6 one row per answer. The decision, and how it relates to the frozen `coder-instructions.md`, is recorded in `analysis/unit-preparation.md` (decision of 2026-11-29).

## Record of use

On 2026-11-29 the tools were run on the real sessions as a functional test: reading 24 sessions (96 answers), a build with a mechanical draft of the Q4 segmentation (never to be used as the segmentation), and the lenient count. Claude saw the totals of that run. The outputs were not kept or committed, and no number from them is used anywhere. The count and the units are to be produced again from the committed tools, at the time the author chooses.

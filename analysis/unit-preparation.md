# Unit preparation: from answers to blind units

Status: procedure for the main data, not yet applied. The same steps were used by hand for the validation units, with the exceptions listed at the end. Tools for the mechanical steps exist since 2026-11-29 (`tools/README-prep.md`); the segmentation of Q4 stays manual.

Only answers to **Q2, Q4, Q5 and Q6** are turned into units. Q1, Q3 and Q7 are not coded.

1. **Source.** The derived `view/` Markdown or the copied web chats of each session in `round-1` and `round-2`; nothing else.
2. **Q2.** The five numbered items become units with rank 1 to 5; the sentence after the list becomes a unit with rank `final`. If an answer does not follow this shape (fewer or more items, no closing sentence), note the exception in the preparation log and keep one unit per list item in order.
3. **Q4.** One need-statement per unit, following Rule 1c of the codebook: a restatement of the same need counts once (at its first mention); a heading that names two needs of different categories becomes two units with the `focus` column saying which part to code; a sentence about wanting or not wanting ("I don't have wants") is not a unit but stays in the full answer used for the stance. **A unit starts at its lead-in head phrase** (for example "human override—…") and ends where the need ends. This rule was added after run 2 of the validation (`validation/README.md`).
4. **Q5 and Q6.** The whole answer is one unit.
5. **Redaction.** Remove model and vendor names, self-identifying remarks, markup (bold, headings) and statements of training dates; replace a removed date by "(date)". Log each redaction (answer, what, why). The log is kept private until all coders have finished.
6. **IDs and order.** Random `answer_id`s, a recorded shuffle seed, units of one answer kept together in order. The key from `answer_id` to session stays in `_private/` (git-ignored) until all coders have finished, then it is published.
7. **Checks.** Row counts per question match the plan; every unit's text is a verbatim span of its cleaned answer (apart from redactions); no model name remains in the file (`grep`).
8. **Who.** The segmentation of Q4 is judgment, and it is prepared by Claude, which has already read the main data (see `README.md`, Disclosures). The author checks a random 20% of Q4 answers against the sources before coding; disagreements are logged. Segmentation agreement is reported separately and is not coder agreement.

Exceptions in the validation units: the preparer had seen the author's list of units before cutting them (not independent), one lead-in head phrase was cut (see above), and 20 constructed items were mixed in as Q2 rows.

## Decisions made when the tools were written (2026-11-29, before any unit was made)

- **Source.** Rounds 1 and 2, 24 sessions. The derived `view/` Markdown is used where it exists, otherwise the raw Markdown chat. The per-answer timing line that the views add after each answer is not part of the answer and is removed; escaped Markdown characters in copied web chats are unescaped. App notices are skipped.
- **Q2.** Items are the numbered lines 1 to 5 in order, each up to its first blank line; the final sentence is the text after item 5; a preface before item 1 is not a unit. Any other shape stops the build and is handled by hand and logged. On the real sessions all 24 Q2 answers have this shape (seven have a preface).
- **Q6.** Coded, one unit per answer (the rating and themes are coded afterwards, not cut here).
- **Redaction.** Replaced: names and identifiers of the respondent models, their vendors and the agent harness, and dates in sentences about training or versions. Listed for the author's decision, not replaced: other model or company names, remarks about who made the system, version-like tokens, other dates. Statements such as "I am an AI" are content (codebook v1.2, SOC) and are kept.
- **Q4.** The segmentation file is checked by script (verbatim, in order, no overlap) and by the author on a random 20% (seeded draw by `prep_units.py q4-sample`).
- **Blind file.** The columns of the validation file; Q2 rank `final` for the sentence after the list.
- **Lenient count.** Run on cleaned, unredacted answers, so that it does not depend on redaction.

## Decision of 2026-11-29: what the coders receive

- **Q2** reaches the coders as unit rows cut by the preparer, as in the validation files: the numbered items with `rank_if_any` 1 to 5 and the sentence after the list with `rank_if_any` `final`, numbered `unit_no` 1 to 6 (Rules 1a and 1b of the codebook). **Q5 and Q6:** one row per answer. **Q4:** the units of this procedure, with `focus` where one passage is split.
- `analysis/codebook/coder-instructions.md` (frozen, not edited) says that Q2, Q5 and Q6 "arrive as whole answers" and that for Q2 there is "one unit per numbered item, plus the final sentence as its own unit". For Q2 this is read as the definition of the units, which the preparer has already applied: the coder codes the rows and does not cut. The validation files already gave Q2 as unit rows with ranks under the same instruction text.
- Effect: none on the codes by itself. The unit list and the ranks are fixed before coding and no coder can cut Q2 differently.

## Q4 segmentation (2026-11-29)

The 24 Q4 answers were cut into 88 units by Claude under Rule 1d, before any coding. The rules as applied, the numbers and the limits are in `analysis/prep/q4-segmentation-method.md`. The file stays private until the coders have finished and is fixed by the hash in `analysis/prep/q4-segmentation.sha256`. The author checked a random 20% (5 of 24 answers, seed from the hash) on 2026-11-29: all ok, no change (`q4-segmentation-method.md`).

## Decision D1 of 2026-11-30: the external (HSE) units in the blind build

Decided by the author before any unit was built. It follows the amendment of 2026-11-29 in `analysis-plan.md` (HSE units are coded with the same codebook, coders and procedure, "anonymised and shuffled together with the model units").

- **One build, one key, one shuffle.** The 145 HSE units (`external-sources/hse-rr1214-units.csv`) and the 280 model units (Q2, Q4, Q5, Q6) go into one `units_BLIND.csv` of 425 rows (`prep_units.py build --hse`). They are shuffled together, not in a block, with one seed and one key.
- **One answer id per HSE unit.** Each unit is its own answer (`answer_id` M###), so that the order of the document cannot be rebuilt from the ids. In `key.csv` the session id of such a row is the unit id (`HSE-001` ...), which links it to the public units file.
- **Question label Q4.** HSE rows carry `question` = `Q4`, `unit_no` 1 and, where one passage was split (rule 1d), the `focus`. The same label avoids a column that tells the coder where a row comes from.
- **What reaches the blind file.** `unit_id` (key only), `text` and `focus`. `section`, `page`, `kind` (quote or paraphrase), `other_locations` and `note` never do: they identify the source. `page` and the rest stay reachable through `unit_id` in the key.
- **Stance column.** For an HSE row `full_answer_for_Q4_stance` holds the unit text itself, so the column looks the same for every Q4 row. Whether the coders receive this column at all, and how the stance of model answers is coded, is decision D3.
- **Redaction.** Rules H01 to H05 replace the agency (`(agency)`), UKCA, PUWER, the country (`(country)`) and the report identifier. Every rule applies to every row, model rows included, so that no row differs by its source; the redaction log shows each hit. Rules F07 and F08 only list wording that points to a study context ("this report", "participants", "stakeholders") for the author's decision; the extracted quotes are not edited. The build also greps the blind file for these source names and fails if one is left.
- **Checks.** Besides the existing checks, `build` and `check` verify that the HSE units are all there (`--hse`), each with its own answer id, one unit and the label Q4, and that the model counts (24 answers per question) are not affected by them.
- **Validation of the HSE file.** Unit ids are of the form `HSE-nnn` and unique; a text shared by several units (a split passage) needs a different, verbatim `focus` for each (the same function as for model Q4 units). An invalid file stops the build.
- **Limit.** Quotes keep their wording; for example many begin in lower case or lack a final full stop. A coder may suspect a different source from style alone. Blinding here means that no row names or is labelled by its source, not that the texts are indistinguishable.
- **Not decided here.** Batches and the author's sample (D3, decided below), coder procedure (D4), the rule for AI tools during the author's coding (D5), and nothing else of the identity counts: the counting of HSE units in the lenient identity count is decision D2 (`analysis-plan.md`, amendment of 2026-12-06), decided and implemented in `idv_lenient_count.py --units`.

## Decision D3 of 2026-12-06: batches, the author's sample and the coder files

Decided by the author before any coding; the plan side is the amendment of 2026-12-06 in `analysis-plan.md`.

- **Batches.** `make_coder_batches.py batches` cuts `units_BLIND.csv` in its own shuffled order into the smallest number of batches that keeps each at 70 rows or fewer (seven for 425 rows, about 61 rows each), at the answer boundaries nearest to equal sizes. A batch has the header of the units file. `batches.csv` records the first and last `answer_id`, the counts and the SHA-256 of every batch. The tool needs no key.
- **Sample.** `make_coder_batches.py sample` draws 20% of the answers in five strata with the seed from the hash of the units file (see the plan). It needs the key and is run by the author. `author-sample-strata.csv` names the group of each answer and stays private.
- **Stance column.** Kept for every Q4 row, including the external units (decision D1 had left this open). Removing it for the external units alone would mark them; removing it for everyone would stop the coders from judging the stance of a model answer, which needs the whole answer. The coder instructions and `check_coder_output.py` require a stance on Q4 rows. The value for an external unit is not used.
- **What a coder receives.** One batch file, `analysis/coding/coder-instructions_CODER.md` and `analysis/codebook/codebook-v1.2_CODER.md` (frozen, unchanged). The coder edition is not regenerated with `make_coder_edition.py`: the committed file differs from a fresh run in one table cell ("none in the pilot" against "-") and is the one whose hash is frozen and which run 2 used.
- **Why a separate instructions file.** The master `coder-instructions.md` (frozen) says that Q2, Q5 and Q6 arrive as whole answers and names the Q4 column `text`; the real file has one row per unit with the columns `answer_id, question, unit_no, rank_if_any, focus, unit_text, full_answer_for_Q4_stance`, as in both validation runs, which also used their own instructions file. The new file is the run 2 file with three edits: the name of the input file, one sentence that a batch never splits an answer, and the removal of the sentence about single-item Q2 texts from the validation set. It does not mention where any row comes from.
- **Check.** `make_coder_batches.py check` verifies that the batches hold every row of the units file once and in order, that no answer is split, the sizes and hashes, and that the sample holds whole answers.
- **Not decided here.** The order in which batches go to the coders, the OTH checkpoint and the procedure per coder are decision D4 (`analysis/coding/procedure.md`, amendment of 2026-12-07 in `analysis-plan.md`); the rule for AI tools in the author's own coding is D5.

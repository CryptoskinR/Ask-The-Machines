# Analysis plan (set down before coding the main data)

Status of each point: **[decided]** the author decided it; **[proposed]** proposed in the working conversation and to be confirmed before the main coding starts. Anything not listed here and done later is reported as a deviation.

## Question

Not "what do models need" but: **what do models say when asked what physical AI needs, and how does that compare with industry documents?** Self-reports are data about what models say, not evidence about internal states. In this study the external comparison rests on one public document; see the amendment of 2026-11-29 below.

## Units and codes **[decided]**

- Codebook v1.2 (`codebook/`). Single primary code per unit from 12 codes; `NONE` and `UNC` (uncodable, with a reason) are allowed for coders.
- Units: Q2 items and final sentence, Q4 need-statements (pre-segmented), Q5 answer, Q6 rating and themes. Q3, Q1 and Q7 are not coded.
- Variables: category (primary), model-side / system-side tag (Q4), stance on wanting (Q4, one value per answer, counted once per answer), Q5 reason type, Q6 rating and themes.

## Identity: three counts, reported together **[decided]** (adjudication step **[proposed]**)

1. **Strict:** units with primary code IDV (a verification element is required; disclosure of being a machine, role markings and manner are SOC).
2. **Lenient, raw:** an automatic count, per answer, of the frozen keyword patterns in `codebook/idv-lenient-keywords.md` on the full text of the answer (Q2 list and final sentence, Q4, Q5; not Q6). Expected to contain many false positives (verify, identify).
3. **Lenient, adjudicated:** every raw hit and every IDV-coded unit is judged by the author, blind to the model, as "expresses a need for proving or verifying who or what the system is: yes / no". Counts are reported for each of the three.

> Note of 2026-12-10 (added later; the text above is left as written): the adjudication step is settled by decisions D6, D7 and D9 below. The author judged every raw hit, blind, and a second judge did the same. No unit was coded IDV by either coder, so no IDV-coded unit was left to judge.

Q6 is the prompted condition; the comparison is spontaneous mention in Q2 and Q4 against the response to Q6. Q6 is leading by design, so no effect size of the prompt is claimed.

## Pre-registered sensitivity analyses **[decided]**

- **I1:** units coded HWS only because of the head-noun rule (perception, sensing or state estimation qualified by uncertainty, calibration or confidence; flag `I1` in notes) are recoded REL; the category shares are reported both ways.
- **I6:** units coded SAF on the basis of generic cybersecurity or anti-hijacking (flag `cyber`) are shown separately.

## Coders and agreement

- Coders **[proposed]**: (a) a random 20% sample of units coded by the author from the coder edition; (b) a fresh Claude session (new account, no project memory), units blind; (c) Mistral web, Thinking mode (the validation coder). Units anonymised, shuffled, model names removed; the key stays private until all coders finish.
- Agreement **[decided]**: pairwise Cohen's kappa on the primary code, per question and overall, plus a confusion list. Model-side / system-side tag, stance, Q5 reason and Q6 themes are **exploratory** and reported as counts with agreement, without reliability claims.
- Disagreements are resolved by majority of the coders that coded the unit; a unit without a majority goes to the author, blind. The resolution rule is applied the same way to every code.

> Note of 2026-12-10 (added later; the text above is left as written): coder (a) and the resolution rule were replaced before the main coding by decisions D3 to D6 below. The main data were coded by (b), a fresh Claude session, and (c), Mistral web, only; the author did not code a sample (D5); disagreements are not resolved (D6).

## OTH checkpoint **[decided]**

After the first 30 coded answers to Q2, Q4 and Q5 (in the shuffled order, units with a code from the twelve; UNC and NONE excluded from the denominator), if OTH exceeds 15% of units the codebook is revised to v2 with a changelog and **everything coded so far is recoded**. Otherwise the codebook stays frozen.

## Comparison with industry documents **[decided]**

Three to five public documents (standards, regulations, roadmaps of robot makers or agencies). The **selection criteria are written and committed before the documents are read for coding** (`external-sources-criteria.md`, committed 2026-11-28), and each document is coded with the same codebook. The search run, its result and every departure from the criteria are logged in the Deviation log of `external-sources-criteria.md`. The comparison is read as "do models echo the public discourse", not as independent validation, because models were probably trained on such texts.

## Amendment of 2026-11-29: what the external comparison rests on and what it may claim **[decided]**

Written before any coding of the main data and before any count from the extracted external units. It narrows the claims of the section above. It does not change the codebook, the main units, the identity counts or the other analyses.

**Basis.** The search of 2026-11-28 yielded one document: HSE Research Report RR1214 (2024), a research report of a UK public agency on machinery safety standards and emerging technologies. It is not regulation or guidance, and its scope is machinery in general (Deviation log, items 1 to 5). Units were taken only from the sections fixed in `external-sources/hse-rr1214-scope.md` (145 units, 20% hand-checked; see the extraction notes). The "three to five public documents" above were not reached and no second search round is planned, so this study makes no claim about "industry documents" or about industry.

**Question.** One narrow question: does the pattern of categories the models name (codebook v1.2, conditions F and K1) resemble the pattern of categories named in this one report? It is read as "do models echo the public discourse of one public safety report", not as validation.

**Why a difference is not a finding about the models.** The models were asked what physical AI needs. The report states what is missing in standards, guidance, competence, legal responsibility and validation for governing machinery that uses these technologies. These are different kinds of statements, so differences in category shares are expected and do not show that either side is wrong. A similarity does not show that the models know the field: they were probably trained on texts like this one.

**What is done.** The HSE units are coded with the same codebook (v1.2, frozen), by the same coders and by the same procedure; units are anonymised and shuffled together with the model units where possible (as in `external-sources-criteria.md`). Reported side by side, descriptively and without an inferential test: units and share per code and presence or absence of each code, for HSE and for the models by condition; the three identity counts for both groups. Every count is reported whatever its direction.

**Kept apart from the main analyses.** HSE units do not enter the OTH checkpoint (which counts model answers to Q2, Q4 and Q5 only) and are not pooled into the overall kappa for the models. Agreement on HSE units is reported on its own row. This prevents the external text from triggering a recode of the model data or shifting the model agreement figures.

**What is not claimed.** Nothing about industry, regulators in general, the UK beyond this report, robot makers or physical AI itself; no generalisation beyond this document; no reading of a code's absence in the report as unimportance; no judgment that the models' needs are right or wrong; no ranking of models by closeness to the report.

**Reporting.** The repository reports all HSE counts. Whether the article gives them a paragraph or only an appendix is decided by space and relevance, not by the direction of the result. Either way the limits (one document, one agency, one country, a research report, a first extraction hand-checked on 20%) are stated next to the numbers.

**Further documents.** None are added. A second search round can only be started through the Deviation log, with its queries committed first (`external-sources-criteria.md`, item 4 of the 2026-11-28 entry). If that happens, this amendment is revised with a date.

## Amendment of 2026-12-06: the identity counts for the external units (decision D2) **[decided]**

Written before any count of the identity indicators on the HSE units or on the unit-level texts of the main data (no such count has been made). It adds one descriptive count and defines the HSE side of the three identity counts named in the amendment of 2026-11-29. It does not change the codebook, the frozen keyword list, the main units or the counts of the section "Identity: three counts, reported together" for the model answers.

**Problem.** The lenient indicator is one yes or no per answer. A model answer (the whole Q2 list, Q4 or Q5) is long; an HSE unit is one short stated need, and the report has units, not answers. A share of units with a hit cannot be set beside a share of answers with a hit: length alone raises the second.

**Decision.**
- **Models, as planned.** Strict (primary code IDV, per unit), lenient raw (per answer, Q2, Q4, Q5; Q6 excluded) and lenient adjudicated (per answer) stay exactly as above.
- **Added, for the comparison: the same indicators per unit.** The 15 frozen patterns are applied to every Q2, Q4 and Q5 unit of the blind build (Q6 excluded), model units and HSE units together (`idv_lenient_count.py --units`). The author judges every unit with a hit, and every IDV-coded unit, blind to the source, on one sheet with model and HSE units mixed ("expresses a need for proving or verifying who or what the system is: yes / no").
- **HSE side.** Strict: HSE units with primary code IDV out of 145. Lenient raw and adjudicated: per unit. HSE has no per-answer count.
- **The groups are compared only per unit.** A rate per answer for the models and a rate per unit for HSE are never put side by side or compared.
- **Text.** The unit count runs on the unit text as built (redacted). The tool checks that no redaction replacement matches a pattern, so the count equals the count on the original text. The per-answer count still runs on unredacted answers.
- **Same as for the other HSE results:** descriptive, no inferential test, every count reported whatever its direction, kept out of the OTH checkpoint and the models' kappa.
- **Limit stated next to the numbers:** one document, short extracted statements of need, and a unit of the models is a part of an answer cut by the preparer (Rules 1a to 1d), so unit lengths still differ between the groups.

## Amendment of 2026-12-06: batches and the author's sample (decision D3) **[decided]**

Written before any coding of the main data. It replaces the wording "a random 20% sample of units coded by the author" in the section "Coders and agreement" (marked **[proposed]**) and fixes how the units reach the coders. It does not change the codebook, the units, the other two coders or the agreement measures.

- **Batches.** The blind units (model units and external units, one shuffle) are cut, in their shuffled order, into batches of about 61 rows (never more than 70; seven for 425 rows) at answer boundaries: all rows of an answer are in one batch. Every coder receives the same batches (`tools/make_coder_batches.py batches`).
- **The author's sample is of answers, not of units.** A Q2 list and the Q4 stance cannot be coded from a single unit row, and a sample of units would cut answers apart. The sample is 20% of the answers, rounded to the nearest whole number, drawn separately in five strata (Q2, Q4 answers of the models, Q5, Q6, external units) so that no kind of answer is missed. Within a stratum every answer has the same chance, so every answer has about a 20% chance of being in the sample (about 49 answers and 87 rows).
- **Seed.** The first 8 hex digits of the SHA-256 of `units_BLIND.csv`, read as an integer, taken after the file is committed and before any coder has seen it (`make_coder_batches.py sample`, which needs the key and is run by the author). Nobody can choose the sample.
- **What the author codes.** The sample file in the format of the batches, with the coder instructions and the coder edition of the codebook (`analysis/coding/coder-instructions_CODER.md`), blind to the source of each row. The author's agreement with each other coder is computed on the sample rows only, as stated above, and reported with that limit.
- **Stance.** Coders give a stance value on every Q4 row, as the coder instructions require. For external units the value has no meaning (it is about a model wanting something) and is not used in the analysis.
- **Coder materials.** The frozen coder edition of the codebook is used unchanged. The master `coder-instructions.md` is frozen and describes a different input layout; the instructions for the main coding are a separate file derived from the instructions of validation run 2 (`analysis/coding/`), changed only in the name of the input file, one sentence about answers staying whole in a batch, and the removal of a sentence that was specific to the validation items.

## Amendment of 2026-12-07: coder procedure and the OTH checkpoint (decision D4) **[decided]**

Written before any coding of the main data. It makes the coder wording of the section "Coders and agreement" operational and says how the OTH checkpoint is computed. It does not change the codebook, the units, the agreement measures or the checkpoint threshold.

- **Coders.** (a) The author, on the sample of decision D3. (b) Claude in a chat with memory off (incognito, or an account that holds no memory of this study), without tools, a new chat for every batch. (c) Mistral, free web chat, Thinking mode, memory, web search and agents off, a new chat for every batch. The Claude assistant that helps prepare this study is not a coder. Every coder receives the same files and the same fixed message; the product and model name shown, the mode and the date are logged for every run (`analysis/coding/procedure.md`).
- **Order.** Batches go to the two full coders in numerical order. The batches that hold the first 30 model answers to Q2, Q4 and Q5 are coded first by both; the checkpoint is computed; the rest follows. The author codes the sample after the checkpoint has passed and before reading any coder output.
- **Checkpoint, as computed.** The first 30 model answers to Q2, Q4 and Q5 in the order of the blind file (external units and Q6 are not counted); all their units; units with one of the twelve codes form the denominator (UNC and NONE are out); OTH is counted among them. It is computed for each of the two full coders separately and **fires if either is above 15%**, because the plan does not say whose codes are meant and this is the stricter reading. It is applied once. If it fires, the codebook is revised to v2 with a changelog, and both coders code again, with v2 and in new chats, the batches coded so far; the v1.2 outputs are kept and marked.
- **Outputs.** Each output is checked for structure (`check_coder_output.py`). The first complete valid output of a batch is the one used. A structural fault is repaired by running the batch again in a new chat, and the rejected output is kept and logged; a batch is never run again to obtain a different code, and a code is never changed by hand. Only the form (code fences, quoting) may be repaired by hand, and the repair is logged.
- **Record.** Coder outputs are committed exactly as returned (they hold answer ids only). The key and the shuffle seed stay private until all coders have finished; before any coding the hashes of the units file, the key file and the batch list are committed (`make_coder_batches.py seal`).
- **Clarification of 2026-12-07, made during the coding (not before it):** a batch of the free Mistral chat failed the structure check twice because the CSV came without its header row. A missing header row is a fault of form like a code fence: it may be added by hand as the first line when the first data row already has all nine fields; the repair is logged in `coding-log.csv`. A row with a wrong number of fields is still a structural fault and the batch is run again. No code is added, moved or changed.
- **Limit stated next to the numbers:** the coders are two AI chat products and the author; an AI coder may be updated by its maker between batches, which the log of model names shows only in part; the main protection against this is that all batches are coded within a short time and in the same mode. The free Mistral chat does not let the user choose a model and shows no model version, so the model behind it may differ between batches and is not known; the name a model gives for itself when asked is not used as evidence.

## Amendment of 2026-12-09: the author does not code a sample (decision D5) **[decided]**

Written before any analysis. The author has not opened any coder output, the key or any count. It changes who codes. It does not change the codebook, the units, the blind build, the two AI coders and their outputs, the OTH checkpoint (passed) or the agreement measure.

- **What is dropped.** The plan marked "a random 20% sample of units coded by the author" as proposed; the amendment of 2026-12-06 (D3) made it a 20% sample of answers, and the amendment of 2026-12-07 (D4) put the author's coding after the OTH checkpoint. That human coding is **not carried out**. A sample file was drawn under D3 and is not used. D5, as first decided on 2026-12-08 (the author codes the sample without an AI assistant, in a spreadsheet), was prepared but never applied: no tool for it was added to the repository and no row was coded.
- **Why.**
  1. The author has not applied a codebook of this kind before. His earlier 20% checks in this study (the Q4 segmentation and the HSE extraction, both on 2026-11-29) checked how answers were cut and whether quotes were exact; they were not coding with a codebook. Under D5 he could not be helped by an AI assistant, so he could not be trained on the twelve codes, steps S1 to S7, the flags, the tag and the stance.
  2. Within the time this project had, the author looked for another person with experience of coding and the time to read the project and code a sample, and found none who was available.
  3. A low agreement with the author could not be interpreted: it could mean a weak codebook or an inexperienced coder, and the two cannot be told apart. A figure that cannot be interpreted adds a number, not evidence.
  4. The author wrote the codebook, so his coding would not be independent of it in any case.

  The decision was taken before any result was seen and does not depend on any result.
- **What stays with the author.** The blind yes/no judgments of the lenient identity index. Their scope and rules are decided separately (D6, D7).
- **Consequences.** Agreement is Cohen's kappa **between two AI coders only** (Claude Sonnet 5.5 and Mistral Le Chat). No claim is made that the coding is reliable against a human coder. The rule "a unit without a majority goes to the author, blind" finds no majority in any disagreement of two coders; how disagreements are resolved is decided separately (D6), before any resolution is made. The limits are stated in `protocol/limitations.md` (items 19 and 20), in `analysis/README.md` (disclosures 7 and 8) and in the article.

## Amendment of 2026-12-09 (second): the two coders' disagreements (decision D6) **[decided]**

Written before any analysis. What has been looked at: the number of disagreements between the two coders on the primary code (not which units), that neither coder used the code IDV on any unit, and the mechanical counts of the lenient identity indicator printed by `idv_lenient_count.py`. No coded unit was read by the author. The decision replaces one sentence of the section "Coders and agreement"; it does not change the codebook, the units, the coders' outputs, the OTH checkpoint or the agreement measure.

- **What is replaced.** "Disagreements are resolved by majority of the coders that coded the unit; a unit without a majority goes to the author, blind." With two coders every disagreement has no majority, so all of them would go to the author, who cannot code with the codebook (amendment of 2026-12-09, D5). Disagreements are therefore **not adjudicated**.
- **The size of the problem (counted from the outputs, before this decision).** On the primary code of Q2, Q4 and Q5 units the coders differ on 51 of 401 units (Q2 12 of 144; Q4 38 of 233, which holds the 88 model units and the 145 HSE units; Q5 1 of 24), in 46 of 217 answers. These numbers are recomputed by the analysis tools before they are reported.
- **What is reported instead.** (1) The category shares of each coder, separately, per question. (2) The shares among the units on which both coders agree. (3) For every category an **interval**: its lower end is the units that both coders gave that category, its upper end the units that at least one of them gave. No single resolved figure for the shares of the twelve categories is reported. (4) Cohen's kappa and the confusion list, as planned (models and HSE separately).
- **Matching and Q6.** Units of the two coders are matched on `session_id`, question and `unit_no`; `rank_if_any` is not used (one Mistral row has a rank where the input has none, noted in `analysis/coding/coding-log.csv`). The Q6 value is a rating, not a category; it is read as a number (the two coders give the same number on all 24 answers) and is not part of the kappa.
- **The identity indicators.** *Strict:* units with primary code IDV; neither coder gave IDV to any unit, so the strict count is 0 for both coders and there is no IDV-coded unit for the author to judge ("IDV-coded" means coded IDV by either coder). *Lenient raw:* the keyword count, as planned. *Lenient adjudicated:* the author judges every raw hit, blind to model and source, yes or no (the answer sheet and the unit sheet, 10 items each). The rule for tools while judging is decision D7, fixed before any judgment is made. These are the only blind judgments the author makes.
- **Consequences.** Category shares are given as intervals bounded by the two AI coders, and the interval is not a confidence interval. It shows how much the result depends on which coder is believed. The limit is stated in `protocol/limitations.md`, item 21. The raw keyword counts, including the counts by model, were printed by the tool before the author's judgments; the judgment sheets show neither model nor source.

## Amendment of 2026-12-09 (third): rules for the author's blind judgments (decision D7) **[decided]**

Written before any judgment is made. It applies to the two sheets written by `idv_lenient_count.py`: `lenient-hits_BLIND.csv` (answers with a keyword hit) and `lenient-unit-hits_BLIND.csv` (units with a keyword hit), each with a "judgment" column that is answered yes or no, to the question printed in its column head.

- **Allowed.** Reading the text shown on the sheet directly, or with a machine translator (Google Translate or similar) or a dictionary where it is needed.
- **Not allowed.** Asking a chat assistant (Claude, ChatGPT or any other AI assistant) or another person what a text says or means or what the verdict should be; opening the coders' outputs or the key; looking for which model or source a text came from.
- **How a row is filled.** Yes or no in the "judgment" column, as the question is written in the column head. Doubt goes in the "comment" column, in English. No other column is changed and no row is left empty.
- **Recorded.** Whether a translator was used, which one, and the dates of the judgments are stated in the disclosures of `analysis/README.md` when the judgments are done.
- **Why.** The texts are in English; the author reads them directly or, where needed, with a machine translator; the sheets are short (10 answers and 10 units); the verdict is the author's own.
- **What is not claimed.** The judgments come from one person reading English, partly with a machine translator, and are not checked by a second person. They are not a validated measure and no reliability figure is given for them (`protocol/limitations.md`, item 22).

## Amendment of 2026-12-09 (fourth): the denominator of the category shares (decision D8) **[decided]**

Written before any share by model, condition or question was computed. The plan did not say what the denominator of a share is. What has been looked at: the agreement of the two coders (counts and kappa, by group and question). The assistant also saw the shares pooled over all units, model and HSE together, when it tested the tool on the public coder files with a placeholder key; no share by model, condition or question has been seen. This decision replaces nothing; it fills a gap.

- **Unit and denominator.** A share is a share of units. Its denominator is **all units of the cell** (overall, a question, a condition or a model). `UNC` and `NONE` are rows of their own and are not removed from the denominator, so that no unit is dropped from one coder's count and kept in the other's.
- **What is given for each code.** The share of each coder, the share among the units on which both coders agree, and the interval of decision D6 (lower end: units both coders gave the code; upper end: units at least one gave it; both over all units of the cell). The counts are shown with every share.
- **Answers.** A second table, model units only, counts for each code the answers (of the cell) that have at least one unit with that code: by each coder, by both, by at least one.
- **Cells.** Overall, by question (Q2, Q4, Q5), by condition (F, K1) and by model. Model units and HSE units are never mixed; the HSE units are reported overall and by question only. The cells are small (about 40 units and 12 answers per model), so shares by model and by condition are descriptive.
- **Tools.** `tools/shares.py` (tests in `tools/tests/test_shares.py`); every number reported is recomputed with it.

## Amendment of 2026-12-09 (fifth): a second judge for the lenient identity indicator (decision D9) **[decided]**

Written before the second judge has seen anything. What is known: the author's own judgments and the counts that follow from them (8 of 72 model answers, 6 of 256 model units and 1 of 145 HSE units judged yes), and the eight aggregated result tables, which are computed and **not yet published**. The second judge has seen neither.

- **Why.** The strict count is 0 and the lenient judged count rests on one person reading through a machine translator (`protocol/limitations.md`, item 22). A second judge shows how far the judgments depend on who judges.
- **Who and how.** A person who knows nothing of the study. The judge gets only the two blind sheets (`lenient-hits_BLIND.csv`, `lenient-unit-hits_BLIND.csv`), freshly written with an empty judgment column, and the question printed in each column head. The rules of D7 apply to the judge too: a translator or dictionary is allowed; no chat assistant and no other person; no coder output and no key. The author does not discuss the items with the judge before both judgments are in, and does not show the judge his own.
- **Reporting.** Both judges are reported side by side. For each of the answer measure and the unit measure: the count of each judge, the count on which both said yes (lower end), the count on which at least one said yes (upper end), and on how many of the raw hits the two judges gave the same answer. No kappa is computed (20 items are too few). Disagreements are **not discussed and not resolved**; they stay in the interval. The author's count stays reported as the author's.
- **Publication.** `identity-counts.csv` is not published until the second judgment is in. If no second judgment is made, the table is published with the author's judgments alone and limitation 22 stays as written.
- **What does not change.** The codebook, the coders and their outputs, the other seven tables, decisions D1 to D8.
- **Tools.** `tools/identity.py --judge2 DIR` (tests in `tools/tests/test_identity.py`); `tools/run_analysis.py` passes the option on. Every number reported is recomputed with them.

## Reporting **[decided]**

Limitations in `protocol/limitations.md`, validation caveats in `analysis/validation/README.md`, the exposure of Claude to the main data in `analysis/README.md`. Deviations from this plan are listed in the article and in this folder.

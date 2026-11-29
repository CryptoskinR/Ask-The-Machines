# External sources: selection criteria

Status: **committed on 2026-11-28, before any candidate document was searched for or read for this purpose.** Deviations from this file are logged below with their date.

## Purpose

To compare what the models said (Q2, Q4, Q5 units) with what public industry and policy documents say that physical AI needs, using the same codebook (v1.2, frozen). The comparison reads as "do the models echo public discourse", not as independent validation: the models were probably trained on texts like these.

## Document types (at most two documents per type, three to five documents in total)

- **A. Regulation or official regulatory guidance** (legislation, or guidance issued by a regulator or public agency) that states requirements for robots or AI-enabled machinery that operate near people.
- **B. Standards-body or intergovernmental publications** whose **full text** is publicly readable.
- **C. Developer or industry publications**: a safety framework, technical report or roadmap from a robot or embodied-AI maker, or from an industry association.

At least one document from each of two types is required. Type C is capped at two so that the comparison does not rest on marketing-leaning texts.

## Inclusion (all must hold)

1. The **full text** is publicly readable without login or payment, and the version and date are identifiable.
2. It addresses the safety, trust, deployment or governance of **robots or embodied AI that act near people** (not software-only AI, not factory cells that exclude people).
3. It contains **statements of need or requirement** (shall, should, must, priorities, or a list of challenges), not only background or advocacy.
4. It was published or last revised **2019 or later**.
5. It is written in English or has an official English text.

## Exclusion

News articles, blog posts, press releases, product pages, analyst reports behind a paywall, papers written by or primarily about language models describing themselves, and documents that are mainly marketing.

## Search protocol (fixed before searching)

1. The queries below are run once per type, in the web search tool, on a recorded date. Record query, date, and the rank of each result considered.
2. For each type, take the **first** result that satisfies all inclusion criteria; if none in the first ten results does, record "none" and do not widen the search to find a document.
3. The author confirms each choice before it is used.
4. Queries (English): "safety requirements for robots operating near humans regulation"; "AI-enabled machinery safety requirements guidance"; "humanoid robot safety standard publicly available"; "embodied AI safety framework technical report"; "robot deployment roadmap safety trust human environments"; "general-purpose robot safety requirements human oversight".

## Extraction of units

1. Only the parts that state needs or requirements for the systems in scope (summary, requirements or safety sections). The scope of each document is recorded.
2. One unit per stated need or requirement, using Rule 1c of the codebook for splitting and restatements; each unit is a short quote (≤ 25 words) or a paraphrase, with its location in the document.
3. Units are anonymised for coding (source name removed, order shuffled together with, and not separately from, model units where possible) and coded by the same coders.
4. Because the documents are copyrighted, the repository stores URL, version, retrieval date, a hash of the saved copy and the coded units (short quotes or paraphrases) only, not the documents.

## What will be compared (descriptive only)

Share of units per code, and presence or absence of each code, for models (by condition F and K1) and for documents (by type). No inferential test is planned; counts and confusion with the models' units are shown side by side. Identity (strict, lenient and adjudicated counts) is reported for both groups.

## Known weaknesses

- Document sets are small and chosen by a fixed protocol, not sampled.
- Documents differ in genre; a regulation and a roadmap do not "need" in the same sense.
- Unit extraction from long documents is judgment-based and is done by Claude, which has read the main data; the author spot-checks 20% of extracted units against the sources.

## Deviation log

### 2026-11-28: search run, protocol gaps and shortfall

1. **Query-to-type mapping (gap, not a deviation).** The protocol says queries are run "once per type" but does not assign queries to types. Mapping used: type A = queries 1 and 2; type B = queries 3 and 6; type C = queries 4 and 5. Standard-mode web search, first ten results per query, run on 2026-11-28 (record in `external-sources/search-log-2026-11-28.md`).
2. **Result.** Type A: none for query 1; HSE RR1214 at rank 1 for query 2. Type B: none (queries 3 and 6; standards are paywalled). Type C: none for query 4; rank 1 of query 5 (chapter "Trust and Safety", Robotics Roadmap for Australia V2, 2021) rejected by the author (criterion 2 and type C not met: mostly drones, vessels, mining and road vehicles; academic draft); rank 7 of query 5 (MassRobotics post) rejected (blog post; full text not identifiable). The search was not widened.
3. **Type reclassification.** HSE RR1214 (2024) is a research report written by HSE staff and states that its opinions do not necessarily reflect HSE policy. It is not regulation or regulatory guidance, so it does not meet the definition of type A. It is accepted as "type A (public-agency research report)" because it was the first result in the fixed search that met inclusion criteria 1, 3, 4 and 5, and criterion 2 in part.
4. **Shortfall.** The protocol requires 3 to 5 documents from at least two types. The search as run yields one document from one type. No second search round has been run. If one is run, its queries will be written and committed before it starts, and it will be logged separately.
5. **Restricted extraction scope.** Criterion 2 (robots or embodied AI acting near people) is only partly met by HSE RR1214, whose scope is machinery in general. Units will be extracted only from the sections listed in `external-sources/hse-rr1214-scope.md`, fixed before extraction.
6. **Extraction decisions (2026-11-28).** Units are statements of a need, requirement, gap or recommendation; risk or concern descriptions without one are not units. A need stated in several places is one unit with all locations listed. The first extraction by Claude (145 units, `external-sources/hse-rr1214-units.csv`) is unchecked until the author's 20% spot check; see `external-sources/hse-rr1214-extraction-notes.md`.
7. **Narrowed claims (2026-11-29).** Because the search yielded one document, and of a reclassified type, the comparison is limited to that document and makes no claim about industry. The HSE units are kept out of the OTH checkpoint and out of the pooled kappa for the models. Full text: the amendment of 2026-11-29 in `analysis-plan.md`.

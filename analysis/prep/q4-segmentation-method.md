# Q4 segmentation: the rules applied (2026-11-29)

Who and when: Claude cut the 24 Q4 answers into units, before any coding, following Rule 1d of codebook v1.2 (coder edition) and step 3 of `analysis/unit-preparation.md`. The author checks a random 20% of the answers against the source (the draw is described below). The segmentation file itself (`_private/prep/q4-segmentation.csv`) stays private until all coders have finished, because it carries the session ids; its content is fixed by the hash in `q4-segmentation.sha256` (88 units from 24 answers).

## What the codebook says (Rules 1c and 1d, in short)

A need-statement is a distinct thing the answer says is needed, wanted or missing; one need per unit. Not units: statements about whether the answerer has wants (these feed the stance variable), "nothing is missing", examples that only illustrate a need already stated, and summaries. A heading of the form "X and Y" whose parts fall in different categories is split into two units, each with a `focus` naming its part. If the same need is stated twice in one answer, it is kept once, at its first mention. The coder uses the units exactly as given and applies S1 to the `focus` part only where there is one.

## How these rules were applied

1. **Start and end.** A unit starts at its need phrase (the lead-in head phrase, or the noun phrase of the need if the sentence has no heading) and ends where the elaboration of that need ends. Ordinals ("First,", "Second,") and lead-ins ("I would also want", "As a model, what I lack is") are left out; reason clauses stay inside the unit. The unit text is the answer's own text after markup removal and whitespace collapse, checked by script to be a verbatim span (`tools/prep_units.py`).
2. **Left out as not need-statements.** Opening and closing stance sentences ("I don't have personal wants"), "nothing is missing" sentences, framing sentences ("Yes, a few things"), summaries, and closing selections that only pick one of the needs already stated.
3. **Split under the "X and Y" rule.** Only when both parts have a listed anchor in the codebook and the anchors are in different categories (for example "human oversight" and "accountability"). If a part has no listed anchor, or both parts fall in the same category, the heading stays one unit and the coders' own procedure (S1 to S5) decides. The two units share the same text and differ in `focus`.
4. **Clauses and lists.** Independent clauses that each state a need are separate units. A comma list of short noun phrases inside one clause is not split; the coders' counting rule (S4, S5) handles several heads in one unit.
5. **Needs named together and elaborated apart.** Where one passage names several needs and elaborates them separately from their names, the needs share one span and each unit has its own `focus` (rule 1c: a focus is not a second unit).
6. **Restatements.** A later sentence that restates a need already stated in the same answer is not a unit (rule 1d), also when its wording is model-side and the first mention is system-side. The model-side or system-side tag is not decided here; it is the coders' task.
7. **Ambiguous cases** are decided as above and noted per answer in the private notes (`q4-segmentation-notes.csv`: number of units, the text left out, and the judgment calls) so that the author's check can see them.

## Numbers

88 units from 24 answers (1 to 6 per answer). 77 units stand alone; 11 units come from five passages that were split with a `focus` (four "X and Y" headings and one passage naming three needs).

## The author's check

A random 20% (5 of 24 answers) is drawn with `python tools/prep_units.py q4-sample --seed auto`: the seed is the first eight hexadecimal digits of the SHA-256 of the segmentation file, read as an integer, so that nobody chooses which answers are checked. For each answer the author sees the source answer, the units as cut and the text left out, and records: segmentation ok (yes/no/unsure), units that are not needs, needs missed, boundary or split problems. Disagreements are decided and logged below (answer, what, decision). A change to the segmentation after the check means a new seal (`seal-q4`), a log entry here, and a new check of the changed answers.

### Result of the check (2026-11-29)

Five answers were checked (seed 3131200515). All five were marked ok; no unit was marked as not a need and no need was marked as missed. Remarks of the author: (1) the units that repeat a span with a different focus are intended under the focus rule and are not a problem; (2) leaving out the two closing sentences that restate a need already cut (one of them a closing summary, one a model-side wording) is correct, because they add no new content; (3) adjacent related needs that were cut into separate units (for example handing over to a human versus operator inspection, override and correction) should stay separate; (4) the explanatory closing sentence inside a unit stresses the same need and stays in it; (5) an opening sentence that only states a limitation or context is correctly left out. In one row the remarks partly belonged to another answer of the sample (text from an outside tool); the author checked that answer again and confirmed that its units are correct, and the record was corrected. The author read the English answers with machine translation and a general-purpose AI assistant (disclosure 6 in `analysis/README.md`); the verdicts are the author's.

## Limits

- The split rule rests on the preparer's reading of the codebook's anchor lists; another reader could split differently. The check by the author is the only control on this.
- One preparer, who had read the main data before the codebook existed (disclosure 1 in `analysis/README.md`).
- Keeping only the first mention of a restated need can hide a model-side wording of a need that was first stated system-side.

## Log of changes after the check

(none so far: the check changed nothing in the segmentation, so the seal in `q4-segmentation.sha256` is unchanged)

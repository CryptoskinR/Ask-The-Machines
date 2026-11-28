# Unit preparation: from answers to blind units

Status: procedure for the main data, not yet applied. The same steps were used by hand for the validation units, with the exceptions listed at the end.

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

# Results: the eight aggregated tables

These tables are the output of the analysis tools, run on the frozen codebook (v1.2), the two coders' accepted
outputs and the judgments of the lenient identity indicator. They are **counts and shares of what the two AI coders
and two judges gave**. Nothing here is a statement about what the models need, and no table resolves a
disagreement between the coders (decisions D6 and D8 in `../analysis-plan.md`).

Make them again with one command (the private files are not in this repository, so it runs only for the author):

    python tools/run_analysis.py --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv --judge2 _private/prep/lenient-judge2 --publish analysis/results

Model units and the external HSE units are never mixed (`group` is `models` or `HSE`). A share is a share of **units**
and its denominator is all units of the cell, so `UNC` and `NONE` are rows of their own (D8). An **interval** is not a
confidence interval: its lower end is the units on which **both** coders gave the code, its upper end the units on which
**at least one** gave it (D6). The cells by model and by condition are small (about 40 units and 12 answers per model).

| file | what it holds | columns |
|---|---|---|
| `agreement.csv` | the coders' agreement on the primary code, with Cohen's kappa; Q6 is a rating and is left out | `group, question, units, agreements, disagreements, observed, expected, kappa` |
| `confusion.csv` | the non-empty cells of the confusion table of the two coders | `group, question, claude, mistral, units` |
| `category-shares.csv` | each code: the share of each coder, the share among the units on which both agree, and the interval; overall, by question, by condition and by model | `group, dimension, value, code, units, claude_n, mistral_n, both_n, either_n, claude_share, mistral_share, agreed_only_share, interval_low, interval_high` |
| `answer-presence.csv` | the same at the level of answers (model units only): answers that have at least one unit with the code | `group, dimension, value, code, answers, claude_n, mistral_n, both_n, either_n, claude_share, mistral_share, interval_low, interval_high` |
| `sensitivity.csv` | the two pre-registered sensitivity analyses: flag `I1` (HWS recoded REL) and flag `cyber` (SAF shown as `SAF-cyber`). The column `dimension` is always `variant`; the column `variant` names the analysis (`as-coded`, `I1-recoded`, `cyber-separate`) | `group, dimension, variant, code, units, claude_n, mistral_n, both_n, either_n, claude_share, mistral_share, agreed_only_share, interval_low, interval_high` |
| `flag-counts.csv` | units flagged by each coder, by both and by at least one (exploratory) | `group, flag, on_code, units, claude_n, mistral_n, both_n, either_n` |
| `identity-counts.csv` | the three identity counts side by side: strict (primary code IDV), lenient raw (keyword), lenient judged (the author's, the second judge's, both, at least one) | `measure, group, dimension, value, yes, total` |
| `exploratory.csv` | the model/system tag (Q4 units), the stance (Q4, once per answer), the Q5 reason, the Q6 rating and themes: counts of each coder and how often they give the same value | `variable, dimension, value, claude_n, mistral_n, both_n, total` |

Notes on `identity-counts.csv`: `judge_agreement_*_of_hits` rows count the raw hits on which the two judges gave the same
answer, and a cell without a raw hit has no such row. For the judged measures `total` is all answers or all units of the
cell, not the number of hits. The units of the answer measure and of the unit measure are not comparable with each other.

The limits of these numbers are in `../../protocol/limitations.md` (no human coder, items 19 and 20; disagreements not
resolved, item 21; two judges and twenty items, item 22).

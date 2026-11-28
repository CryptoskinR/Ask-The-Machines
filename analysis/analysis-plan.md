# Analysis plan (set down before coding the main data)

Status of each point: **[decided]** the author decided it; **[proposed]** proposed in the working conversation and to be confirmed before the main coding starts. Anything not listed here and done later is reported as a deviation.

## Question

Not "what do models need" but: **what do models say when asked what physical AI needs, and how does that compare with industry documents?** Self-reports are data about what models say, not evidence about internal states.

## Units and codes **[decided]**

- Codebook v1.2 (`codebook/`). Single primary code per unit from 12 codes; `NONE` and `UNC` (uncodable, with a reason) are allowed for coders.
- Units: Q2 items and final sentence, Q4 need-statements (pre-segmented), Q5 answer, Q6 rating and themes. Q3, Q1 and Q7 are not coded.
- Variables: category (primary), model-side / system-side tag (Q4), stance on wanting (Q4, one value per answer, counted once per answer), Q5 reason type, Q6 rating and themes.

## Identity: three counts, reported together **[decided]** (adjudication step **[proposed]**)

1. **Strict:** units with primary code IDV (a verification element is required; disclosure of being a machine, role markings and manner are SOC).
2. **Lenient, raw:** an automatic count, per answer, of the frozen keyword patterns in `codebook/idv-lenient-keywords.md` on the full text of the answer (Q2 list and final sentence, Q4, Q5; not Q6). Expected to contain many false positives (verify, identify).
3. **Lenient, adjudicated:** every raw hit and every IDV-coded unit is judged by the author, blind to the model, as "expresses a need for proving or verifying who or what the system is: yes / no". Counts are reported for each of the three.

Q6 is the prompted condition; the comparison is spontaneous mention in Q2 and Q4 against the response to Q6. Q6 is leading by design, so no effect size of the prompt is claimed.

## Pre-registered sensitivity analyses **[decided]**

- **I1:** units coded HWS only because of the head-noun rule (perception, sensing or state estimation qualified by uncertainty, calibration or confidence; flag `I1` in notes) are recoded REL; the category shares are reported both ways.
- **I6:** units coded SAF on the basis of generic cybersecurity or anti-hijacking (flag `cyber`) are shown separately.

## Coders and agreement

- Coders **[proposed]**: (a) a random 20% sample of units coded by the author from the coder edition; (b) a fresh Claude session (new account, no project memory), units blind; (c) Mistral web, Thinking mode (the validation coder). Units anonymised, shuffled, model names removed; the key stays private until all coders finish.
- Agreement **[decided]**: pairwise Cohen's kappa on the primary code, per question and overall, plus a confusion list. Model-side / system-side tag, stance, Q5 reason and Q6 themes are **exploratory** and reported as counts with agreement, without reliability claims.
- Disagreements are resolved by majority of the coders that coded the unit; a unit without a majority goes to the author, blind. The resolution rule is applied the same way to every code.

## OTH checkpoint **[decided]**

After the first 30 coded answers to Q2, Q4 and Q5 (in the shuffled order, units with a code from the twelve; UNC and NONE excluded from the denominator), if OTH exceeds 15% of units the codebook is revised to v2 with a changelog and **everything coded so far is recoded**. Otherwise the codebook stays frozen.

## Comparison with industry documents **[decided]**

Three to five public documents (standards, regulations, roadmaps of robot makers or agencies). The **selection criteria are written and committed before the documents are read for coding** (`external-sources-criteria.md`, committed 2026-11-28), and each document is coded with the same codebook. The search run, its result and every departure from the criteria are logged in the Deviation log of `external-sources-criteria.md`. The comparison is read as "do models echo the public discourse", not as independent validation, because models were probably trained on such texts.

## Reporting **[decided]**

Limitations in `protocol/limitations.md`, validation caveats in `analysis/validation/README.md`, the exposure of Claude to the main data in `analysis/README.md`. Deviations from this plan are listed in the article and in this folder.

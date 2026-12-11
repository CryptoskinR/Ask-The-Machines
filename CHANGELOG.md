# Changelog

## 1.0.0 (2026-12-11): coded and analysed

- Blind coding of the 24 main sessions by two AI coders (Claude Sonnet 5.5 with memory off; Mistral Le Chat, model not shown): 425 sealed blind rows in 7 batches each; the OTH checkpoint passed (D4).
- The planned analysis, run with `tools/run_analysis.py`: agreement of the coders (kappa), category shares by question, condition and model with intervals, answer-level presence, the sensitivity analyses `I1` and `cyber`, the three identity counts, and exploratory variables. The eight aggregated tables are in `analysis/results/`.
- Decisions recorded as dated amendments in `analysis/analysis-plan.md` before the step they govern: D5 (the author's 20% human sample is not carried out; no human coder), D6 (disagreements are not resolved; shares as intervals), D7 (rules for the author's blind yes/no judgments), D8 (denominator of the shares), D9 (a second judge for the lenient identity indicator).
- Six analysis tools with tests (94 unit tests in all; synthetic data only).
- Released after all coding and judgments: the key, the seed, the Q4 segmentation and the lenient-count sheets with both judges' answers (`analysis/unblinded/`). The key matches the hash sealed before coding (`analysis/coding/build-seal.txt`).
- New limitations 19 to 22 and disclosures 7 to 10 (no human coder; coders not fully independent of the study; disagreements not resolved; two judges, 20 items).
- Name unified to Mohammad M. Nazemi in `tools/LICENSE`, `CITATION.cff` and `.zenodo.json`.
- DOI of this version: 10.5281/zenodo.25076375 (all versions: 10.5281/zenodo.24617969).

## 0.1.0 (2026-11-28): pre-analysis release

Protocol, raw and derived session records, the codebook frozen before coding (tag `codebook-v1.2-frozen`), validation runs, the analysis plan and the criteria for external sources. No findings. DOI 10.5281/zenodo.24617970.

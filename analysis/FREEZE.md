# Freeze: codebook v1.2

**Frozen at the commit tagged `codebook-v1.2-frozen`.** Prepared 2026-11-28. The main sessions (`round-1`, `round-2`) have not been coded.

## What is frozen

The files in `codebook/` listed in `codebook/checksums.sha256`:

| File | Role |
|---|---|
| `codebook-v1.2.md` | master codebook (12 codes, numbered rules, worked examples) |
| `codebook-v1.2_CODER.md` | coder edition produced from the master with `tools/make_coder_edition.py` (non-coding text removed) |
| `coder-instructions.md` | prompt and output format for blind coders |
| `idv-lenient-keywords.md` | the lenient identity indicator (patterns frozen; not tuned on the pilot) |
| `idv-validation-set.csv` | 20 constructed identity items (a development set; used twice) |
| `dev-coding-pilot.csv` | the author's coding of the pilot units |
| `codebook-issues.md` | boundary decisions and resolution log as written by the codebook session |

Check: `cd analysis/codebook && sha256sum -c checksums.sha256`.

## How the open points of `codebook-issues.md` were closed

| Point | Resolution |
|---|---|
| Q6 theme threshold (I16) | Left open on purpose. Q6 themes are **exploratory**: counts only, no reliability claim. |
| N1 (reading of "first 30 answers", OTH denominator) and N2 (mechanical `I1` flag) | Accepted as implemented in v1.1 and v1.2. |
| DSK-N-01 Q4 "self-state" tag | Coded REL / S by the author and by the second coder in both runs. No change. |
| Which two Q5 answers disagreed | Not passed back to the codebook session, to avoid fitting wording to two items. Run 2: Q5 category 12 / 12, reason 11 / 12 (one reason omitted by the coder). |
| Blind check of V21 to V23 and re-run on Q4 tags and Q5 reasons | Done in run 2 (`validation/`): identity items 20 / 20, no false positives. |
| Agreement on units not quoted as examples | Reported in `validation/README.md`: run 1, 62 of 63; run 2, 20 of 21. |

## Known weak spots, watched during the main coding

- SAF versus OVS for units that mention a stop mechanism together with a person who answers for it (run 2 showed a possible side effect of the v1.2 worked example).
- Ties between categories (rule S5) and what counts as "one anchor" (rule S4).
- Model-side versus system-side tag for "self-state" and "own limits".
- Q6 themes LIM and TRU.
- The strict identity indicator is narrow by design; the lenient indicator has many false positives. Both are reported (`analysis-plan.md`).

## After the freeze

- The codebook, the coder edition and the instructions do not change while the main data is coded.
- The only planned reason to change them is the OTH checkpoint in `analysis-plan.md`. A change then produces v2 with a changelog, and everything coded so far is recoded.
- Any other error found later is reported as a deviation, with the unit and the code affected, not silently fixed.

## Post-freeze correction (line endings only)

After the tagged commit `98322f5`, verification showed that two frozen files, `idv-validation-set.csv` and `dev-coding-pilot.csv`, did not match their recorded SHA-256. Cause: both were written with CRLF line endings, and Git on Windows stored them with LF. **The text of the two files is unchanged** (the hashes are equal after normalising line endings). The tag is left where it is. A later commit:

- replaces `analysis/codebook/checksums.sha256` with the hashes of the files as committed (LF);
- adds `.gitattributes` so these files keep LF on every platform;
- corrects the same cause for two verbatim pilot-0 files (`FLT-P0-ALL.md`, `GRK-P0-ALL.md`), whose recorded hashes were for CRLF versions.

Nothing in the codebook, the coder edition, the instructions or the keyword list was changed.


# OTH checkpoint: result

Computed on 2026-12-07 with `tools/oth_checkpoint.py compute`, as fixed in the amendment of 2026-12-07 (`../analysis-plan.md`, section "Coder procedure and the OTH checkpoint").

## Result

The first 30 model answers to Q2, Q4 and Q5 in the order of the blind file hold 97 units. Every unit was coded with one of the twelve codes by both coders (no UNC or NONE).

| Coder | Units | OTH | Share | Threshold |
|---|---|---|---|---|
| Claude | 97 | 2 | 2.1% | more than 15% |
| Mistral | 97 | 5 | 5.2% | more than 15% |

**The checkpoint passes. The codebook stays at v1.2, frozen.** Files used: `outputs/claude_batch-01.csv` to `claude_batch-03.csv` and `outputs/mistral_batch-01.csv` to `mistral_batch-03.csv` (for Mistral batch 1 the second attempt, the first having been rejected for a missing header row; see `coding-log.csv`).

Command:

```
python tools/oth_checkpoint.py compute --units _private/prep/build/units_BLIND.csv --key _private/prep/build/key.csv \
  --coder claude analysis/coding/outputs/claude_batch-01.csv analysis/coding/outputs/claude_batch-02.csv analysis/coding/outputs/claude_batch-03.csv \
  --coder mistral analysis/coding/outputs/mistral_batch-01.csv analysis/coding/outputs/mistral_batch-02.csv analysis/coding/outputs/mistral_batch-03.csv
```

## Deviation from the planned order

The procedure (`procedure.md`, steps 2 and 5) says that both coders code the first batches, the checkpoint is computed, and only then the remaining batches are coded. Batches 1 to 3 of both coders were coded and committed first, as planned. The checkpoint was then not computed before batches 4 to 7 were coded: the author forgot to run it, and it was computed **after** both coders had coded all seven batches. The author noticed this before any analysis and computed it at once.

Effect: none on the result, which depends only on the codes of batches 1 to 3, committed (pushed) before batches 4 to 7 were coded and unchanged since, and the coders did not know the figures. The only risk of the changed order would have been recoding batches 4 to 7 if the checkpoint had fired; it did not. The order of events is reported with the results.

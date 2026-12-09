# How the main coding is run (decision D4)

Procedure for the coding of the main data. The plan side is the amendments of 2026-12-06 (D3) and 2026-12-07 (D4) in `../analysis-plan.md`; the tools are described in `../../tools/README-prep.md`. Written before any coding.

**Note of 2026-12-09:** the author's sample (the Author row of the table, step 6 and `author_sample.csv`) is **not carried out**; see the amendment of 2026-12-09 in `../analysis-plan.md`. The text below is left as it was written.

## Who codes, and with what

| Coder | How | Notes |
|---|---|---|
| Claude | A chat with **memory off** (incognito) or an account that holds no memory of this study. No Project, no tools (web search, artifacts, code). A **new chat for every batch.** | Note the model name shown, the mode (thinking on or off) and the date, and keep them the same for all batches. |
| Mistral | Free web chat, **Thinking** mode, memory, web search and agents off. A **new chat for every batch.** | As in the validation runs. The free chat (chat.mistral.ai) lets the user choose no model and shows no version: log `Mistral Le Chat (free); model not shown`. A model name the chat gives when asked is a self-report, not evidence of the model: if it is recorded, it goes in `note` and is marked unverified. |
| Author | The sample file `author-sample_BLIND.csv` (20% of the answers, decision D3), same instructions and codebook. | Starts after the checkpoint has passed. The rule for AI tools while coding is decision D5. |

Every coder gets the same three files per batch (`tools/make_coder_batches.py package` builds a folder for each): `codebook-v1.2_CODER.md` (frozen, unchanged), `coder-instructions_CODER.md` and the batch file. The only message sent is the text in `packages/PROMPT.txt`. No other explanation is given to a coder.

## Where files live

Committed (public):
- before any coding: `analysis/coding/units_BLIND.csv`, `batches.csv` and `build-seal.txt` (hashes of the units file, of the private key file and of the batch list; made by `make_coder_batches.py seal`);
- during coding: every coder output exactly as returned, in `analysis/coding/outputs/` (`claude_batch-01.csv`, `mistral_batch-01.csv`, ..., `author_sample.csv`; a rejected output as `claude_batch-02_rejected-1.csv`), and `coding-log.csv`. These files hold answer ids only, no name of a model.

Git-ignored (`_private/`): the key and the shuffle seed, `answers.csv`, the redaction log and candidates, the batch files and packages in `_private/coding/`, `author-sample-strata.csv` (it names the group of each answer). Zip files are ignored by the repository's `.gitignore`. The key and the seed are published only after all coders have finished.

## Steps

1. **Seal the build** (once, before any coder sees a batch). After `prep_units.py build --hse` and the review of the redaction candidates: `make_coder_batches.py batches`, `sample`, `check`, `package`, then `seal`. Run `pii_scan.py`, commit and push the three files in `analysis/coding/`.
2. **First batches.** `oth_checkpoint.py prefix` says how many batches hold the first 30 model answers to Q2, Q4 and Q5 (the prefix, probably 1 to 3). Both coders code these batches first, in numerical order.
3. **For each batch and each coder:** open a new chat, attach the three files of the package, paste the message of `PROMPT.txt`, wait for the CSV, copy it into `analysis/coding/outputs/<coder>_batch-NN.csv`. Then `check_coder_output.py <output> _private/coding/batch-NN_BLIND.csv`. Add a line to `coding-log.csv`. Commit.
4. **Rules for outputs.** The first complete valid output of a batch is the one used. If the check finds a structural fault (rows missing or duplicated, a code not allowed, no CSV), run that batch again in a new chat, keep the rejected file, and log both attempts. Never run a batch again to get a different code, and never change a code by hand. Only the form may be repaired by hand (a code fence around the CSV, quoting, and, since the clarification of 2026-12-07, a missing header row when the first data row already has all nine fields), and the repair is logged. A quoting repair is made with `tools/requote_coder_output.py` (deterministic: it joins the extra fields back into `text_short` or `notes` with the commas they had, stops if a row can be read in no or in several valid ways, and changes no value); the raw file is kept as `<coder>_batch-NN_unquoted.csv` and the log note says `requoted with requote_coder_output.py`. Nothing else is added, moved or removed. A batch that fails twice is logged and discussed before anything else is done.
5. **Checkpoint.** When both coders have finished the prefix: `oth_checkpoint.py compute --coder claude ... --coder mistral ...`. It uses the first 30 model answers to Q2, Q4, Q5 (not Q6, not the external units), the units with one of the twelve codes, each coder separately, and fires if any coder has more than 15% OTH. The checkpoint is applied once. Its result is in `checkpoint-result.md`.
   - **Passes:** the codebook stays frozen; continue with the remaining batches (step 3).
   - **Fires:** stop. The codebook is revised to v2 with a changelog, a new coder edition is made and committed, the coder outputs of the prefix batches are kept (marked `v1.2`), and both coders code the prefix batches again with v2 in new chats. No second checkpoint.
6. **The author's sample.** After the checkpoint has passed, and before reading any coder output (save and check the outputs, but do not open them).
7. **When every coder has finished,** the key, the seed and the logs are handed over for the analysis and later published. Until then nothing in `_private/` is committed or sent.

## `coding-log.csv`

One line per attempt: `coder, batch, date_utc, product_and_model_as_shown, mode, memory, attempt, check_result, note`. `memory` is `off` (incognito or no memory of the study). The log holds no account name, e-mail address or chat link.

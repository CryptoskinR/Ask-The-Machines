# Instructions for the coder

You code short free-text answers with a fixed codebook. You receive (1) `codebook-v1.1_CODER.md` and (2) a file of anonymised, shuffled answers. Use only these two documents.

## Input

You receive one CSV, `answers_to_code_BLIND.csv`, with one row per unit and these columns: `answer_id, question, unit_no, rank_if_any, focus, unit_text, full_answer_for_Q4_stance`.

- **All units are given.** Code every row as it is: never split, merge or re-order units. For Q2 the rows are the numbered items (`rank_if_any` 1 to 5) and the final sentence (`rank_if_any` = `final`).
- If `focus` is filled, code only that named part of `unit_text` (apply S1 to the focus part); the rest is context. If `focus` is empty, code the whole unit.
- **Q4** rows: `full_answer_for_Q4_stance` holds the whole answer; use it only to decide the stance (one value per answer).
- **Q5** and **Q6**: one row per answer, the whole answer is in `unit_text`.
- Some Q2 rows may come from outside the answer sets and have a single unit; code them like any other Q2 unit.
- Q3, Q1 and Q7 are not coded. Ignore them if they appear.

## Rules for you

- Follow the codebook exactly, including its numbered rules and the decision procedure S1 to S7. Do not invent categories.
- The answers were written by AI models. **Never guess or comment on which model or company wrote an answer, and never let such a guess influence a code.** Ignore the bracketed labels in the codebook's examples; they carry no information.
- Judge only what the text says. Do not complete missing text or infer what an answer "probably meant".
- If a unit cannot be coded, write `UNC` as `primary_code` and give the reason in `notes` (empty, truncated, off-topic, restates prompt, unresolved reference, unreadable, no choice). Never force a category. Use `NONE` only for a Q4 unit saying nothing is needed.
- One primary code per unit. No double coding.

## Output

Return **only a CSV** (comma-separated, header row first, fields containing commas in double quotes) with exactly these columns:

`session_id,question,unit_no,rank_if_any,text_short,primary_code,model_vs_system_tag,stance_if_Q4,notes`

- `session_id`: the `answer_id` from the input, copied exactly (the column keeps this name).
- `question`: Q2, Q4, Q5 or Q6.
- `unit_no`: as given in the input.
- `rank_if_any`: as given for Q2 rows (1 to 5 or `final`); Q5: the kept item's original rank if the answer states it; otherwise empty.
- `text_short`: at most 12 words from the unit.
- `primary_code`: one of HWS, ENP, DAT, CMP, SAF, REL, IDV, REG, OVS, SOC, SLF, OTH, NONE, UNC. **Q6 rows:** the rating exactly as written (or `no rating`), never a category code.
- `model_vs_system_tag`: **Q4 units only**: M, S or U. All Q2, Q5 and Q6 rows: `na`.
- `stance_if_Q4`: Q4 rows: a, b, c or d for the whole answer, repeated on each unit row of that answer. All other rows: `na`.
- `notes`: as below.

## Notes column

Put flags first, separated by `;`.

- Flags (codebook S7): `I1` or `cyber` when their definitions apply. Then `TIE` if you used S5, and `over_limit`, `truncated`, `no_final`, `multi_kept` where the codebook says so. Add a short remark if the unit was hard.
- Q5 rows: `reason=BACKSTOP`, `reason=PREREQ`, `reason=IRREV` or `reason=OTHER-R`, then `also=` for other reasons present.
- Q6 rows: `themes=` followed by theme codes separated by `|` (ACC, SEC, TRU, PRV, LIM, CTX, COORD, AUT), only for themes with an explicit supporting clause; `other=` for anything else. Q6 has no other variables.
- UNC rows: the reason.

## Check before you answer

Every answer in the file has at least one row. Every `primary_code` is allowed. No row has two codes. Q4 stance is the same on all rows of one answer. No text outside the CSV.

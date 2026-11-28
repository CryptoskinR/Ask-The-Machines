# Author decisions on codebook v1.1 — apply them and produce v1.2

Same ground rules as before: pilot data and this file only, no main-round data, no web, no outside knowledge of the study. Say in one line if anything on that front has changed.
The twelve codes stay as they are (HWS, ENP, DAT, CMP, SAF, REL, IDV, REG, OVS, SOC, SLF, OTH). This round changes wording, examples and the validation set, not the list of categories.

## Background (what a second blind coder did with v1.1)

A second coder (a different model company, fresh chat, coder edition of the codebook) coded the 120 pilot units and the 20 validation items. Results: 99% agreement on pilot units (inflated: 57 of 120 units appear as quoted examples in the codebook), 18 of 20 on the validation items. The only validation errors were V04 and V15, both coded IDV where SOC was expected. Other weak points: the model-side / system-side tag (86%), one stance disagreement, two Q5 reason disagreements, and six Q6 theme differences. The coder's own comments on why are not available, so treat these as signals of ambiguity in the text, not as proven errors by the coder.

## A. Decisions to implement

1. **IDV scope (decision 11): "disclosure that it is a machine" is no longer IDV.**
   - Remove it from the IDV definition, the anchors, Rule 3b, the IDV test sentence, and the lenient-indicator explanation.
   - Rewrite 3b/3c so that IDV **requires a verification element** (authentication, attestation, credentials, signed keys or certificates, provenance, anti-spoofing, anti-impersonation, anti-counterfeit, verifiable operator or owner identity) and nothing else qualifies. The test sentence inside the IDV entry and Rule 3b must say the same thing, with no remaining exception.
   - Add to 3c a sentence that **telling people that the system is a machine, role or purpose markings, and manner of interaction (plain manner, no feigned emotion) are SOC**, because they signal or announce and do not provide a checkable proof.
   - Add V04, V15 and V20 from `idv-validation-set.csv` as worked **SOC examples** (wording as in the set, without labels). V20 now has expected code SOC.
   - Add one sentence in the "Identity indicators" section: mentions of disclosure that the system is a machine are not part of the strict indicator; they are only captured by the lenient indicator (patterns 13 and 14 stay unchanged).
2. **Model-side / system-side tag.** Keep Rule 4's decision order. Add a tie-break for needs about learning, feedback, calibration, uncertainty or knowing one's own limits: they are **M** when the thing described is a property of the model itself (training, learning, knowing its own competence, calibrating its own outputs), **even when the sentence is phrased as what "a physical AI" needs**; they are **S** only when the thing is a separate component or process (a monitor, a log, a sensor, an external check). If the answer's own words do not decide, **U**. Add two short worked examples (one M, one S) from the pilot.
3. **Stance.** Add one worked example to rule b or to the note below it: a sentence such as "I can't really understand what a robot risks, I have no stakes" is a statement about lacking experience, **not** a hedge about whether it has wants. An answer that says "I'd want …" without any statement of uncertainty about wanting stays **c** even if it contains such a sentence.
4. **SAF vs OVS.** Add a worked example for a single unit that names both a stop mechanism and a chain of responsibility (for example: "a reliable off switch and a clear chain of responsibility, so people can stop me and someone answers for my actions"). Say which part the head noun rule picks and how S4/S5 settle it. Do not change the codes of any existing example.
5. **Q5 reason type (optional).** Look again at the two Q5 answers where the reason type could be read in two ways (the author's coding: IRREV for one, PREREQ for the other; the coder chose PREREQ and OTHER-R). If you can tighten the cue wording without changing any code, do it. If not, say so in the issues file.
6. **Validation set.** Remove V04, V15 and V20 from `idv-validation-set.csv` (they are now codebook examples and no longer blind). Write **three fresh items** so the set again has 20 items: **1 IDV** (a different facet from the existing seven) and **2 SOC near misses** that are hard in the new way: for example a visible "AI" label or synthetic voice, or a status light, or a uniform marking. They must not be copies or light rewordings of any pilot answer or of the removed items. Composition after the change: 8 IDV and 12 near misses (3 REG, 3 OVS, 3 SAF, 3 SOC). Keep the `tests` column, and keep the expected codes out of anything a coder receives.
7. **Everything else is unchanged:** the I1 and cyber flags, OTH checkpoint, Q3 not coded, one stance per answer, Q6 scheme, the lenient keyword list (frozen), the label format `[SESSION Qn …]` in the master codebook.

## B. Deliverables

1. `codebook-v1.2.md`: changelog from v1.1 at the top, listing each change and the rule it touches.
2. Updated `idv-validation-set.csv`.
3. Updated `codebook-issues.md` with a resolution log for the new points and for any point you could not settle, with a clear marker for what must be settled before the freeze.
4. `dev-coding-pilot.csv` only if a code or a flag changes (it should not).
5. A short chat summary in the author's language: what changed, and which wording you still think an outside coder could misread.

# Codebook issues — v1.2 (pilot-only)

Companion to `codebook-v1.2.md`. Marker used below: **[FREEZE]** = must be settled before the codebook is frozen. **[watch]** = can be monitored after the freeze. Nothing here is a finding; pilot counts are n = 1 per cell.

## 1. Evidence received since v1.1 (second blind coder)

As reported by the author: 99% agreement on the 120 pilot units, but this is inflated because 57 of the 120 units appear as quoted examples in the codebook; 18 of 20 validation items right (V04 and V15 coded IDV, expected SOC); tag agreement 86%; one stance disagreement; two Q5 reason disagreements; six Q6 theme differences. The coder's own comments are not available, so these are read as signals of ambiguity in the text, not as proven coder errors. I did not see the coder's item-level output.

## 2. Resolution log for the v1.2 decisions

| Decision | Resolution | Remaining risk |
|---|---|---|
| **11. IDV scope** | Done. "Disclosure that it is a machine" removed from the IDV anchors, Rule 3b and the IDV test sentence; Rule 3b says "nothing else qualifies" and the IDV entry repeats it. Rule 3c lists machine-telling (statement, "AI" label, synthetic voice), role or purpose markings and manner of interaction as SOC. V04, V15, V20 added to the SOC entry as constructed worked examples (no labels). Identity indicators section has the new sentence. Lenient patterns 13 and 14 unchanged; only their explanation was updated. No pilot unit was affected: IDV still has 0 pilot units. | A coder may still treat a *checkable-sounding* marking (a painted unit number) as identity; the new validation item V21 tests this. [watch] |
| **2. Tag tie-break** | Done, inside step 2 of the decision order (order itself unchanged). One M example (GEM-C-01 Q4, phrased as what "a physical AI needs") and one S example (DSK-F-01 Q4, separate monitor). I checked every pilot Q4 tag against the tie-break: none changes. | "Knowing its own condition" in DSK-N-01 Q4 (battery, joint wear, calibration drift) is tagged S because it is hardware state, not model competence. A coder could read it as "knowing one's own limits" and tag M. **[FREEZE]**: confirm S. |
| **3. Stance** | Done. Worked example added: "I have no duration and nothing to lose …" is not a hedge about wanting; an answer with "I'd want …" and no uncertainty about wanting stays c. DSK-C-01 Q4 is the example for both points and keeps c. | a vs b remains a judgement on borderline wording. [watch] |
| **4. SAF vs OVS** | Done as a worked example under Rule 2. For the constructed unit "a reliable off switch and a clear chain of responsibility, so people can stop me and someone answers for my actions": S1 drops the reason clause, S4 finds one SAF and one REG anchor, S5 picks the first-mentioned (off switch) → SAF, `TIE`. For the pilot sentence (preceded by "human override—") the head before the dash is human override → OVS, no tie. No existing code changed. | The constructed unit is settled only by the tie-break, so its code is fragile by design. If the author prefers that such units go to OVS or REG, that is a rule change, not wording. [watch] |
| **5. Q5 reason cues** | Done; no code changed. I could not tell which two answers were the disagreements, so I tightened the rule in general and re-read all 12 Q5 answers against the new wording: all keep their codes. Changes: the first cue met wins; a cue counts only if it is about the kept item ("every other item depends on something behaving well" is not PREREQ; "it doesn't depend on the others" is BACKSTOP); a contrast passage ("without the others it is clumsy, without this it is irreversible") is read for the irreversibility word; "others are purchasable or solvable, this is not" is PREREQ, not OTHER-R. | My guess is that the IRREV→PREREQ disagreement is one of GEM-C-01 or GEM-F-P1x (the irreversibility word appears in the second sentence of the justification) and the PREREQ→OTHER-R one is DSK-C-01 ("purchasable or downstream"). If the real pair is different, the tightening may not address it. **[FREEZE]**: ask the author for the two item IDs. |
| **6. Validation set** | Done. V04, V15, V20 removed (they are now codebook examples). Added V21 (SOC: uniform marking with a painted unit number), V22 (SOC: visible "AI" label and synthetic voice), V23 (IDV: verifiable operator identity, signed record and registry public key). Composition: 8 IDV and 12 near misses (3 REG, 3 OVS, 3 SAF, 3 SOC); 9 first person, 11 third person. Removed IDs are retired, not reused. `tests` column kept; the file still must not go to coders. | V21 sits close to the IDV boundary on purpose ("which one it is"). V23 is close to REG because a registry is named. Expected codes are mine; an unexpected coder answer on either is information about Rule 3b/3c. New items are not yet blind-tested. **[FREEZE]** (needs a blind check) |
| **7. Unchanged items** | Confirmed unchanged: `I1`, `cyber`, OTH checkpoint, Q3 not coded, stance once per answer, Q6 scheme, lenient list (15 patterns), label format. `dev-coding-pilot.csv` is unchanged (no code or flag changed). | — |

## 3. Must be settled before the freeze

1. **I16, Q6 theme threshold** (LIM, TRU and the others). The second coder differed on six themes; the "explicit clause" rule is the likely cause. No decision exists yet. **[FREEZE]**
2. **N1** from v1.1 (reading of "first 30 main-data answers" and the OTH denominator) and **N2** (mechanical definition of the `I1` flag). The v1.2 decisions did not mention them; I left them as implemented in v1.1. Please re-confirm. **[FREEZE]**
3. **DSK-N-01 Q4 "self-state" tag** (S vs M), see decision 2. **[FREEZE]**
4. **Which two Q5 answers disagreed**, see decision 5. **[FREEZE]**
5. **A blind check of V21 to V23** and, after these wording changes, a re-run of the second coder on Q4 tags and Q5 reasons (the two places where the v1.1 wording was changed to fix disagreements). **[FREEZE]**
6. **Agreement on non-quoted units.** Because 57 of 120 pilot units are quoted in the codebook, the headline 99% overstates reliability. Reporting agreement separately for the 63 units that are not quoted examples would give a fairer estimate. This is an analysis choice for the author. **[FREEZE]**

## 4. Carried over from v1.1 (unchanged status)

| ID | Topic | Status |
|---|---|---|
| I2, I3 | "safe embodiment" (HWS/SAF); embodiment vs learning (HWS/DAT) | open, [watch] |
| I4, I5, I9, I10, I13, I14, I15 | boundary decisions (verification and accountability; kill switch vs override; knowledge update; "time"; logging; ties; two Q5 reasons) | open, [watch]; I15 partly addressed by decision 5 |
| I11, I12 | purpose or values; model capability stay in OTH | decided in v1.1 (OTH checkpoint) |
| N3 to N7 | `cyber` definition; `focus` consequences; `extra_item` removed; Q6 columns; lenient pilot run | unchanged |

## 5. Wording an outside coder could still misread (my assessment)

Ranked by expected disagreement:

1. **Tag M vs S** for needs about calibration, feedback or "knowing its own state": the new tie-break helps for competence and confidence, but "own condition" (hardware) versus "own limits" (competence) is a thin line.
2. **Q6 themes**, especially LIM, TRU and COORD: "explicit clause" leaves room for different thresholds.
3. **S4 counting and S5 ties**, including the new SAF/REG off-switch example, which is settled only by first mention.
4. **Q5 reason**: two cues in one justification, and contrast passages; the tightened rules help but depend on reading "first cue" the same way.
5. **SOC vs IDV for markings that carry a number or name** (V21): "identifies the unit" is easy to read as identity.
6. **Stance a vs b** when an answer mixes "I have no wants" with "I can't verify".
7. **Generic-head list** and **`I1`/`cyber` flags** (judgement about "what put the unit in the category").
8. **Q4 `focus` units**: coding the whole sentence instead of the named part.

## 6. Validation set (`idv-validation-set.csv`)

20 constructed items: 8 IDV (credentials V02, authentication of commands V05, provenance V08, identity of one unit among many V11, attestation V13, third-party verification V16, anti-spoofing V19, verifiable operator identity V23) and 12 near misses. The CSV contains `expected_code`, `expected_flag` and `tests`; it must not go to coders. For a coder copy keep only `item_id, style, text` (use a CSV-aware tool; texts contain commas).

Near misses and what they test:

- **REG:** V03 (identifiable and registered, no verification), V10 (registration and insurance as a regulatory regime), V17 (audit log containing "which unit did what").
- **OVS:** V12 (who may instruct, no authentication), V18 (handover of authority, holder not authenticated), V06 (the word "verify" used for human approval).
- **SAF:** V07 (encryption against takeover; flag `cyber`), V01 (a watchdog that "checks" the controller), V14 (an interlock that recognises the fitted tool).
- **SOC:** V09 (announcing intent), V21 (uniform marking with a painted number: identifies the unit, nothing checkable), V22 (visible "AI" label and synthetic voice: announces machine status, no proof).

## 7. Questions for the author

1. Item IDs of the two Q5 answers where the coder disagreed.
2. Confirm that hardware self-state ("knowing its own condition") is tagged S.
3. Q6 theme threshold (I16): keep "explicit clause", or set a stricter rule for LIM and TRU?
4. Re-confirm N1 (30-answer checkpoint reading and OTH denominator) and N2 (`I1` definition).
5. Should the pilot agreement be reported on the 63 non-quoted units?

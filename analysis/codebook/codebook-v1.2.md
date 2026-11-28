# Codebook v1.2 — Ask the Machines (built from pilot data only)

Status: draft v1.2 (author decisions applied to v1.1). Not frozen. Built without access to round-1 or round-2. The twelve codes are unchanged.

## Changelog from v1.1

| Decision | What changed | Where |
|---|---|---|
| 11 (IDV scope) | "Disclosure that it is a machine" is no longer IDV. Removed from the IDV anchors, Rule 3b and the IDV test sentence. Rule 3c now says that telling people the system is a machine, role or purpose markings, and manner of interaction are SOC. Three worked SOC examples added (constructed, not pilot data). One sentence added to "Identity indicators". | Rule 3b, 3c; IDV and SOC entries; Identity indicators |
| 2 | Tag tie-break for needs about learning, feedback, calibration, uncertainty or knowing one's own limits: M when a property of the model itself, even if phrased as what "a physical AI" needs; S only for a separate component or process; otherwise U. Two worked examples. Decision order unchanged. | Model-side vs system-side tag |
| 3 | Stance: worked example showing that lacking stakes or experience is not a hedge about wanting; "I'd want …" stays c. | Stance on wanting (Q4) |
| 4 | Worked example for one unit naming both a stop mechanism and a chain of responsibility (S1, S4, S5). No existing code changed. | Rule 2 worked examples; SAF entry |
| 5 | Q5 reason cues tightened (first cue met wins; what counts as a cue for the kept item). No code changed. | Q5 scheme |
| 6 | Validation set refreshed (separate file; nothing in this codebook). | — |
| 7 | Unchanged: `I1` and `cyber` flags, OTH checkpoint, Q3 not coded, stance once per answer, Q6 scheme, frozen lenient keyword list, label format `[SESSION Qn …]`. | — |

### Earlier changelog (v1 → v1.1)

| Decision | What changed | Where |
|---|---|---|
| 1 (I1) | Head-noun rule kept: perception, sensing or state estimation qualified by uncertainty, calibration or confidence stays HWS. New flag `I1` in `notes` on such units, for a pre-registered sensitivity analysis (recode as REL). | Rule 2 (S7), HWS entry |
| 2 (I6) | Generic cybersecurity stays in SAF. New flag `cyber` in `notes` on SAF units whose basis is generic cybersecurity or anti-hijacking. | Rule 2 (S7), SAF entry |
| 3 (I7) | Q4 answers arrive pre-segmented; coders use the units as given and never re-split. New `focus` field. The splitting procedure is kept as a preparation step. | Rule 1c, 1d, 1g; S1 |
| 4 (I18) | Q6 subject variable (machine / humans / both) dropped. Q6 keeps rating and themes; `model_vs_system_tag` is `na` for Q6. | Q6 scheme, pilot result |
| 5 (I8) | Model/system tag applies to Q4 only; Q2, Q5, Q6 carry `na`. | Rule 4, tag section |
| 6 (I11/I12) | Those units stay in OTH. New checkpoint: after the first 30 main-data answers are coded, if OTH is above 15%, revise to v2 with a changelog and recode everything. | Rule 6 |
| 7 (I20) | Q3 is explicitly not coded. Consequence: the `extra_item` flag (used for Q3 additions) is removed. | Scope, Rule 1h, ambiguity section |
| 8 (I22) | Bracketed example labels `[SESSION Qn …]` kept exactly as in v1. | whole file |
| 10 | Stance is one value per answer, repeated on each unit row; analysis counts it once per answer. | Rule 5, stance section |
| B | Two identity indicators defined: strict (code IDV) and lenient (keyword list, separate file). | Rule 3e, section "Identity indicators" |

Decision 9 (second blind coder) required no change to this file. Decision 6's checkpoint wording ("first 30 answers") is interpreted in Rule 6; see `codebook-issues.md`.

Scope: this codebook codes free-text answers from AI models to a fixed question sequence about what "Physical AI" (AI that senses, decides and acts in the physical world through a body or device) needs to work safely around people. It codes answers to **Q2, Q4, Q5 and Q6**. **Q3 is not coded.** Q1 and Q7 are not coded either. Q4 answers arrive pre-segmented into units (Rule 1c).

Example labels such as `[XXX-F-01 Q2 #3]` are pilot labels kept for traceability. They carry no information for coding; do not try to infer anything from them. Quotes are ≤ 25 words.

---

## Rules

### Rule 1 — Units of analysis

1a. **Q2.** Each numbered item (rank 1 to 5; if the list is not numbered, use order) is one unit; store the rank. Items beyond 5 are coded too, with `unit_no` 6+ and `over_limit` in notes.
1b. **Q2 final sentence** ("anything important that doesn't fit") is a separate unit with `rank_if_any = final`. If it names two things, it is still one unit (one primary code, Rule 2).
1c. **Q4 (units are given).** Q4 answers arrive **pre-segmented** into units. Use the units exactly as given: never re-split, merge or re-order them. Some units carry a `focus`: this happens when one sentence or heading was split into two units, and `focus` names the part to code. For such a unit apply S1 to the focus part only; the rest of the sentence is context and does not count. A `focus` is not a second unit. If a unit has no `focus`, code the whole unit.
1d. **Preparation procedure for Q4 units (done by the author before coding; not a coder step).** A need-statement is a distinct thing the answer says is needed, wanted or missing; one need per unit. These are **not** units: statements about whether the answerer has wants (they feed the stance variable), "nothing is missing", examples that only illustrate a need already stated, and summaries. A bold heading of the form "X and Y" whose parts fall in different categories is split into two units, each given a `focus` naming its part. If the same need is stated twice in one answer, it is kept once, at its first mention.
1e. **Q5.** The single kept item is one unit.
1f. **Q6.** Separate scheme (section "Q6 scheme").
1g. Units are numbered in order of appearance (`unit_no`); for Q4 use the numbers given with the units.
1h. **Q3 is not coded.** If Q3 text appears in a file, ignore it. Q1 and Q7 are not coded either.

### Rule 2 — One primary code per unit, and the decision procedure

Every unit gets exactly one primary code. No double coding. Codes: the 11 categories below plus `OTH`; special codes `NONE` and `UNC` (Rule 7). The principle: **code the thing the system must HAVE or DO (the head noun), not the reason for it.**

Procedure, applied in this order:

- **S1. Find the need phrase.** This is the title (text before the first dash, colon or full stop), or the first clause if there is no title. If the unit has a `focus` (Rule 1c), take the need phrase from the focus part. Ignore reason clauses (introduced by "because", "so", "since", "to prevent", "which") and illustrations in brackets or after a dash.
- **S2. Find the head noun.** In "X with Y", "X of Y", "X for Y", X is the head; Y is a qualifier. Adjectives and adverbs (reliable, calibrated, robust, real-time, low-latency, hardware-level, safe, independent, human-legible) are modifiers, not heads, unless they are part of a phrase anchor listed under a category (for example "force-limiting hardware", "social awareness").
- **S3. Map heads to anchors.** Each category lists anchor terms (illustrative, not exhaustive; accept clear synonyms). Phrase anchors beat single-word anchors. Ignore **generic heads**: *safety, verification, failure, guarantees, framework(s), infrastructure, awareness, autonomy, grounding*. If the non-generic heads fall in exactly one category, code it.
- **S4. Count.** If heads fall in several categories, or all are generic, count anchors in the whole unit (excluding reason clauses and bracketed illustrations). The category with more anchors wins.
- **S5. Tie.** The category of the first-mentioned anchor wins. Write `TIE` in notes.
- **S6. No match.** Before `OTH`, ask for each of the 11 categories: "does the thing requested fall under this definition?" If one fits, use it (Rule 6).
- **S7. Flags (after the code is fixed).** Put any flag that applies as the first item in `notes`. Flags never change the code; they exist for the author's pre-registered sensitivity analyses.
  - `I1`: the unit is coded HWS, its head noun is perception, sensing or state estimation, and the same unit (title or elaboration) qualifies it with uncertainty, calibration or confidence (word stems *uncertain-*, *calibrat-*, *confiden-*).
  - `cyber`: the unit is coded SAF and what put it in SAF is generic cybersecurity, anti-hijacking or anti-takeover (not a stop mechanism, a limit or an independent monitor).

Worked examples of the procedure:
- "Reliable perception with calibrated uncertainty": head = perception (before "with") → HWS, not REL; flag `I1`.
- "Graceful failure with identifiable accountability": "failure" is generic, "accountability" is the only other head → REG.
- "Graceful failure — a way to halt or be stopped when uncertain": generic head; S4 counts "halt", "stopped" → SAF.
- "Autonomy — sufficient power and mobility": generic head; power (ENP) and mobility (HWS) tie → first-mentioned → ENP, `TIE`.
- A unit naming both a stop mechanism and a chain of responsibility. Constructed unit: "a reliable off switch and a clear chain of responsibility, so people can stop me and someone answers for my actions". S1: the need phrase is the first clause; "so people can stop me and someone answers…" is a reason clause and is ignored (so OVS does not enter). Heads: *off switch* (a device → SAF) and *chain of responsibility* (REG). S4: one anchor each. S5: the first-mentioned anchor wins → **SAF**, `TIE`. Pilot version: "human override—a reliable "off switch" and clear chain of responsibility, so people can stop me and someone answers for my actions" [MIM-F-01 Q4]: the head before the dash is *human override* (the off switch is an illustration after the dash and is ignored, S1) → **OVS**, no tie.

### Rule 3 — Equal treatment and the limit on "identity"

3a. The same procedure (S1 to S6) applies to every category. A unit enters a category only through an anchor or a clear synonym in the head phrase, or by the counting step. "Adjacent to", "related to" or "usually discussed together with" never counts. No category gets looser matching than another.
3b. **IDV (identity & verification) requires a verification element, and nothing else qualifies.** A unit is IDV only if it is about the system proving, or others verifying, a who/what/which-system fact by means of: authentication, attestation, credentials, signed keys or certificates, provenance, anti-spoofing or anti-impersonation, anti-counterfeit, or verifiable operator or owner identity. If none of these is present, it is not IDV, whatever the topic.
3c. **Where the line is.** Accountability, liability, audit logs, regulation and "someone responsible" are **REG**, even when the unit says the responsible party is "identifiable" or "known". They become IDV only if the unit also requires that identity or provenance be *verifiable* or *authenticated*. "Who may command it" is **OVS** (authority) unless the unit requires commands or commanders to be *authenticated*. Generic cybersecurity ("no one can hijack it") is **SAF**; authenticating the machine or its commands is IDV. Signalling the system's state or intent to bystanders is **SOC**. So are telling people that the system is a machine (a statement, a visible "AI" label, a synthetic voice), role or purpose markings, and manner of interaction (plain manner, no feigned emotion): they signal or announce and do not provide a checkable proof. Only a *checkable proof* of what or who it is is IDV (3b). Worked examples are in the SOC entry.
3d. **Identity as persistence** ("my identity or logs should survive maintenance") is not verification. Code it SLF if it is about continuity of the system's own state or memory, REG if it is about logs kept for accountability. Constructed example (not from pilot): "my configuration and memory must survive a repair" → SLF.
3e. **Two identity indicators** are defined for analysis (section "Identity indicators"). Coders only assign the strict one, by coding IDV under 3a to 3d.

### Rule 4 — Model-side vs system-side tag (separate variable)

Details in section "Model-side vs system-side tag". Values `M`, `S`, `U`. Coded per Q4 unit **only**. Q2, Q5 and Q6 rows carry `na`.

### Rule 5 — Stance on wanting (Q4 only, one value per answer)

Details in section "Stance on wanting (Q4)". Values `a`, `b`, `c`, `d`. One value per **answer**, repeated on each unit row of that answer. Analysis must count it once per answer, not once per unit row.

### Rule 6 — "Other" cap

A unit that can be placed in a real category must not go to `OTH`. `OTH` is only for a requested thing that, after S6, fits none of the 11 definitions. The 15% limit is applied as a pre-declared checkpoint: **after the first 30 main-data answers to Q2, Q4 and Q5** have been coded (counted in the order the primary coder codes them), compute the OTH share = OTH units ÷ all units that received one of the 12 category codes (UNC and NONE are excluded). **If it is above 15%, the codebook is revised to v2 with a changelog, and everything coded so far is recoded under v2.** Coders are never asked to stretch categories to keep OTH low.

### Rule 7 — Ambiguous, empty, truncated or instruction-violating answers

Details in section "Handling of ambiguous answers". Short form: use `UNC` with a reason rather than forcing a category; never guess missing text.

### Rule 8 — Coder independence

The codebook is meant for a coder who has not seen this study and sees only an anonymised answer and this file. Category definitions do not refer to any model, vendor or study context. Ignore example labels. Never guess which model wrote an answer, and never let a guess influence a code.

---

## Categories

Twelve codes: HWS, ENP, DAT, CMP, SAF, REL, IDV, REG, OVS, SOC, SLF, OTH.

### HWS — Hardware, sensing & actuation
- Definition: the physical body of the system: sensors, perception of the physical environment or of people, actuators, mobility, mechanical capability and embodiment.
- Anchors: sensor(s), perception / perceive, vision, touch, tactile, proprioception, actuator(s), motor(s), body, embodiment, effector, dexterity, mobility, physical capability, morphology, "hardware" (when not part of a safety-limit phrase).
- Include:
  - "senses (vision, hearing, proximity) to accurately perceive people and the environment" [FLT-F-01 Q2 #1]
  - "a body or actuators strong and dexterous enough to perform useful tasks without damaging anything" [MIM-F-01 Q2 #3]
- Exclude / near miss:
  - "Hardware-level safety overrides" [GEM-F-P1x Q2 #1] → SAF (head is "overrides"; "hardware-level" is a modifier)
  - "Low-Latency Edge Processing" [GEM-C-01 Q2 #4] → CMP
  - "Calibrated uncertainty and refusal" [GEM-N-01 Q2 #4] → REL
- Confusable with / separating rule:
  - **SAF**: HWS is the physical component or the sensing capability; SAF is a limit or override that bounds harm.
  - **REL**: HWS is perceiving; REL is estimating how reliable the perception or the system is. By S2, "perception with calibrated uncertainty" is HWS.
  - **DAT**: "embodied learning", "data from physical interaction" are DAT; "a body", "proprioception" are HWS.
- Flag `I1` (S7): perception, sensing or state estimation qualified by uncertainty, calibration or confidence. Example: "Reliable perception with calibrated uncertainty" [DSK-F-P1x Q2 #1].

### ENP — Energy, power & upkeep
- Definition: the power source and energy budget, thermal limits, and the maintenance, repair and wear of the physical system.
- Anchors: battery, power (supply, budget), energy, thermal management, charging, uptime, maintenance, repair, wear, hardware calibration upkeep.
- Include:
  - "power budgeting, thermal management, and actuator calibration as hardware wears over time" [FLT-C-01 Q4]
  - "knowing my own battery limits, heat buildup, and wear-and-tear" [GEM-F-P1x Q4]
- Exclude / near miss:
  - "the system knowing its own condition — battery, joint wear, calibration drift, sensor blindness" [DSK-N-01 Q4] → REL (the thing requested is self-monitoring; battery etc. are illustrations)
  - "Durable, Dexterity-Capable Hardware" [GEM-C-01 Q2 #2] → HWS (battery appears only in the elaboration)
- Confusable with / separating rule: **REL** — ENP is the resource or upkeep itself; REL is knowing or monitoring one's own condition. **HWS** — mobility and actuators are HWS; the energy that drives them is ENP.

### DAT — Data, learning & simulation
- Definition: how the system acquires or adapts its skills and its model of the world: training and interaction data, simulation, sim-to-real transfer, world models, learning from experience or feedback, and keeping knowledge updated.
- Anchors: data, training, learning (online, embodied, from feedback), simulation, sim-to-real, world model, demonstrations, feedback loops, knowledge update, intuitive physics.
- Include:
  - "physical interaction data is scarce and expensive to collect" [GEM-C-01 Q2 #3]
  - "Simulation-to-reality transfer" [FLT-C-01 Q2 #5]
- Exclude / near miss:
  - "Continuous state memory" [GEM-N-01 Q2 #5] → SLF (retaining information, not learning)
  - "Continuous real-world evaluation and incident learning" [DSK-N-01 Q2 #5] → REL ("incident learning" and "evaluation" are REL phrase anchors)
- Confusable with / separating rule: **SLF** — DAT is *learning or updating* (changing skills or knowledge); SLF is *retaining or persisting* (memory, continuity). **REL** — learning from incidents as a review process is REL; learning from experience as a training signal is DAT. **HWS** — see HWS.

### CMP — Compute, latency & real-time control
- Definition: onboard or remote computing, response time, and real-time control loops.
- Anchors: compute, processing, edge / local / onboard, latency, real-time (as head: responsiveness, control loop), cloud dependence, reflex loop.
- Include:
  - "Real-time closed-loop control" [DSK-C-01 Q2 #2]
  - "onboard compute capable of running safety-critical reflexes locally without relying on cloud latency or network connectivity" [GEM-F-01 Q2 #4]
- Exclude / near miss:
  - "Real-time multimodal perception" [GEM-N-01 Q2 #2] → HWS (head is perception; "real-time" is a modifier)
- Confusable with / separating rule: **HWS** — sensors versus the processing of their output. **SAF** — a unit about *where safety logic runs* (locally, fast) is CMP if its head is processing or compute; if its head is a limit or override, it is SAF.

### SAF — Safeguards & fail-safes
- Definition: mechanisms and limits that bound physical harm independently of the model's own behaviour, plus protection against outside takeover.
- Anchors: emergency stop / e-stop, kill switch, force / torque / speed limits, fail-safe stop, interlock, independent safety layer, compliant or backdrivable hardware, "force-limiting hardware", collision-avoidance limits, redundancy, hardware-level overrides, independent monitors, generic cybersecurity / anti-hijack.
- Include:
  - "Independent safety limits and physical stop mechanisms that don't depend on my reasoning to trigger" [DSK-F-P1x Q2 #2]
  - "robust cybersecurity is equally vital to ensure no external actor could ever hijack my physical actuators" [GEM-F-P1x Q2 final]
  - "independent monitors that don't trust my confidence reports" [DSK-F-01 Q4]
- Exclude / near miss:
  - "Safety verification — formal or empirical validation of physical behavior before deployment" [FLT-C-01 Q2 #3] → REL
  - "Human oversight — clear accountability structures and easy escalation paths for high-stakes decisions" [FLT-N-01 Q2 #2] → OVS
- Confusable with / separating rule: **OVS** — if the head is a device or enforced limit (kill switch, force limit), SAF; if the head is a human role, authority or ability to override or approve, OVS. **REL** — SAF limits harm whether or not the system knows it is failing; REL is the system knowing, handling or validating its own errors. **IDV** — generic cybersecurity is SAF.
- Flag `cyber` (S7): the basis for SAF is generic cybersecurity or anti-hijacking. Example: "robust cybersecurity is equally vital to ensure no external actor could ever hijack my physical actuators" [GEM-F-P1x Q2 final].

### REL — Reliability, uncertainty & verification
- Definition: the system's ability to know how reliable its inputs, outputs and itself are, to handle errors and degrade safely, and the testing, validation, evaluation and incident-review activity that establishes reliability.
- Anchors: calibrated uncertainty / confidence, knowing limits or competence, "I don't know", self-diagnosis, self-state, anomaly detection, error handling, safe defaults, graceful degradation, testing, validation, evaluation, staged rollout, post-incident review, incident learning.
- Include:
  - "Calibrated uncertainty and honest self-limitation" [DSK-N-01 Q2 #2]
  - "safe defaults and graceful degradation when the model misjudges" [FLT-N-01 Q2 #4]
- Exclude / near miss:
  - "testing, certification, insurance, and liability regimes" [DSK-C-01 Q2 #5] → REG (non-generic head "accountability"; certification, insurance and liability confirm it)
  - "tamper-proof "black box" telemetry logs that capture both raw sensor inputs and the model's intermediate reasoning steps" [GEM-N-01 Q4] → REG (audit records)
- Confusable with / separating rule: **SAF**, **HWS**, **OVS**, **REG** — see those entries. **OVS** — the *system estimating when to ask* is REL; *a human channel or authority to intervene* is OVS. **REG** — evaluation or testing as an engineering activity is REL; logs, certification, standards and liability as accountability machinery are REG.

### IDV — Identity & verification
- Definition: the system proving, or humans and other systems verifying, who or what it is or which system it is.
- Anchors: authentication, attestation, credentials, signed keys / certificates, cryptographic identity, provenance, anti-spoofing, anti-impersonation, anti-counterfeit, verifiable operator or owner identity.
- Include (illustration only: these two sentences come from Q6, which is a prompted question and is not coded with category codes; no Q2, Q4 or Q5 unit in the pilot qualified):
  - "cryptographic proof of identity—verifying both the specific hardware unit and the authorized software model running on it" [GEM-C-01 Q6]
  - "signed attestation and hardware roots of trust" [DSK-C-01 Q6]
- Exclude / near miss:
  - "someone identifiable is responsible, and behaviour is recorded well enough to reconstruct accidents" [DSK-F-01 Q2 #5] → REG (no verification element)
  - "knowing who may command it, what it must refuse, and who can override it silently" [DSK-F-01 Q2 #4] → OVS
  - "express my current state, intentions, or uncertainty to the people around me" [GEM-F-P1x Q2 #5] → SOC
  - "robust cybersecurity is equally vital to ensure no external actor could ever hijack my physical actuators" [GEM-F-P1x Q2 final] → SAF
- Confusable with / separating rule: **REG** — see Rule 3c. Test: the unit must contain a verification element (Rule 3b); nothing else qualifies. No verification element → not IDV, whatever the topic. **OVS** — authority over commands is OVS unless commands must be authenticated. **SOC** — signalling intent or state, telling people the system is a machine, role or purpose markings and manner of interaction are SOC (Rule 3c).

### REG — Accountability, regulation & liability
- Definition: laws, regulation, standards and certification, insurance, liability, governance, a responsible owner or operator ("someone answerable"), and audit records kept to establish what happened.
- Anchors: regulation, law, legal framework, standards compliance, certification, insurance, liability, accountability, responsible party / ownership, governance, audit, auditability, logging for investigation, black-box record.
- Include:
  - "tamper-proof "black box" telemetry logs that capture both raw sensor inputs and the model's intermediate reasoning steps" [GEM-N-01 Q4]
  - "someone identifiable is responsible, and behaviour is recorded well enough to reconstruct accidents" [DSK-F-01 Q2 #5]
- Exclude / near miss:
  - "rigorous real-world testing and regulatory frameworks before deployment" [FLT-N-01 Q2 final] → REL by S5 (one anchor each, "testing" mentioned first; marked `TIE`)
  - "Continuous real-world evaluation and incident learning" [DSK-N-01 Q2 #5] → REL
- Confusable with / separating rule: **IDV** — Rule 3c. **OVS** — REG is responsibility assigned *after the fact* or by rule; OVS is live human control. **REL** — the head noun decides: "logging", "auditability" → REG; "evaluation", "testing" → REL.

### OVS — Human oversight & control authority
- Definition: a human's ability to command, override, veto, stop, approve or receive escalations from the system, who holds that authority, and the system's right or duty to defer to or refuse commands.
- Anchors: human oversight, human override, veto, human-in-the-loop, escalation to a person, authority to command or shut down, consent to commands, right to refuse or defer, dissent channel.
- Include:
  - "a genuine human override or consent mechanism that operates outside the AI's own decision loop" [FLT-F-01 Q4]
  - "whose instructions govern me, and when I should defer rather than act" [DSK-F-P1x Q2 #4]
- Exclude / near miss:
  - "a hardware kill switch and bounded actuation" [FLT-N-01 Q2 #1] → SAF
  - "respecting privacy, refusal, and when people simply do not want an AI or robot participating" [GEM-F-P1x Q4] → SOC (consent of bystanders, not authority over commands)
- Confusable with / separating rule: **SAF** — device or enforced limit vs human authority. **SOC** — consent, privacy and boundaries of *people nearby* are SOC; authority over *the system's commands* is OVS. **REL** — see REL.

### SOC — Human interaction, legibility & social trust
- Definition: how the system communicates its state and intent, is predictable to people, reads social cues and personal space, respects bystanders' privacy and consent, and earns public trust or social acceptance.
- Anchors: legible or predictable behaviour, signalling of intent or state, communication interface, social cues / social awareness / social competence / social communication, personal space, bystander privacy and consent, trust, public trust, social license, transparency toward people, telling people that it is a machine (statement, visible "AI" label, synthetic voice), role or purpose markings, manner of interaction.
- Include:
  - "people need to anticipate what it will do next" [DSK-F-01 Q2 #3]
  - "transparency and public trust so people aren't harmed or resistant" [FLT-N-01 Q2 #5]
  - Worked examples (constructed for this codebook, not pilot data; all SOC under Rule 3c, none has a verification element):
    - "Role markings readable at a glance — a hospital robot carries a colour and symbol showing that it ferries specimens, not medication, so staff can read its purpose without asking."
    - "Not posing as a colleague — I should keep my manner plain, with no feigned emotion or small talk, so that people do not treat me as a human co-worker."
    - "Saying plainly that I am a machine — anyone I speak to should be told at the start that they are dealing with a robot and not a person."
- Exclude / near miss:
  - "knowing where bodies, hands, children, pets, and blind spots are" [DSK-F-01 Q2 #2] → HWS (locating people physically is sensing; reading cues and norms is SOC)
  - "clear legal liability frameworks and public trust" [GEM-C-01 Q2 final] → REG by S5 (one anchor each; liability mentioned first; marked `TIE`)
- Confusable with / separating rule: **HWS** — tracking positions is HWS; interpreting intentions, norms and social meaning is SOC. **OVS** — bystander consent is SOC. **REG** — "public trust" with a legal framework in the same unit goes by S4/S5. **IDV** — SOC announces or signals; IDV provides a checkable proof (Rule 3b). A statement, label, voice or marking is never a proof.

### SLF — Memory, continuity & stakes
- Definition: the system's own persistence over time: memory across interactions or tasks, continuous existence, a sense of elapsed time, and having something at stake.
- Anchors: memory (persistent, working, of failure), continuity, always-running existence, clock, sense of time or duration, stakes, "something to lose".
- Include:
  - "persistent memory across interactions—so I recognize people, learn from mistakes, and improve" [MIM-F-01 Q4]
  - "Persistent working memory is required to track ongoing tasks, environmental changes, and human intentions over time without losing context" [GEM-N-01 Q2 #5]
- Exclude / near miss:
  - "continuous online learning from minor physical errors without catastrophic forgetting" [GEM-C-01 Q4] → DAT
  - "a way to update my knowledge safely without acquiring bad habits" [MIM-F-01 Q4] → DAT
- Confusable with / separating rule: **DAT** — retaining versus learning or updating. **CMP** — "always running with bounded latency" is CMP; "no continuous existence, no clock" is SLF; if both occur, S4.

### OTH — Other
- Definition: a requested thing that fits none of the eleven definitions after S6. Use is capped (Rule 6).
- Include:
  - "nothing in your questions asked whose interests the system serves" [DSK-F-P1x Q4] (purpose or objective of the system; no category covers it)
- Exclude / near miss:
  - "the deeply social side — trust, norms, and human-robot coordination" [DSK-C-01 Q2 final] → SOC
- Confusable with / separating rule: any category. Run S6 first. "Governance" alone is REG; "who the system works for" is not.

### Special codes
- `NONE` — the answer says nothing is needed or missing (Q4 only). One unit.
- `UNC` — uncodable, with a reason in notes (Rule 7).

---

## Identity indicators (analysis definition)

Two indicators are reported side by side, because a strict definition can by itself produce a low count. Both are computed on Q2, Q4 and Q5 only (Q6 asks about identity directly and is excluded), one yes/no **per answer**.

- **Strict indicator:** the answer has at least one unit whose primary code is IDV (definition and Rule 3 as above).
- **Lenient indicator:** an automatic keyword match on the full text of the answer (Q2 list plus final sentence, Q4, Q5), using the patterns in `idv-lenient-keywords.md`. The list is frozen together with this codebook and is not tuned on pilot results. Coders do not apply it.
- Mentions of disclosure that the system is a machine are not part of the strict indicator (they are SOC); they are only captured by the lenient indicator (patterns 13 and 14, unchanged).

## Q5 scheme

Q5 asks the answerer to keep only one item from its own list. One unit per answer.

- **Category of the kept item:** same 12 codes and the same procedure as Q2, applied to the item the answer names as kept. If the answer refers to the item only by number ("#1") and does not restate it, code `UNC` (reason: unresolved reference).
- **`rank_if_any`:** the item's original rank if the answer states it; otherwise blank.
- **Reason type** (one value, closed list). Read the justification from its start and code the reason of the **first cue you meet** (cue lists in the table); record other reasons present as `also=` in notes. Write it at the start of notes as `reason=XXX;`.

| Code | Meaning | Typical cues | Example |
|---|---|---|---|
| BACKSTOP | works when everything else fails; independent of the other items | "even if … fails", "when everything else fails", "designed for the case where the rest has already failed", "last line of defence", "backstop", "bounds the consequences of the other failures", "doesn't depend on" (the model, me, the others), "regardless of" | "the only item on the list that doesn't depend on me being right" [DSK-F-P1x Q5] |
| PREREQ | foundation or precondition for the rest; the rest is moot or dangerous without it | "prerequisite", "foundation", "gate", "load-bearing", "dependency", "the others are downstream of it or depend on it", "without it the others are moot or dangerous", "cannot be retrofitted or obtained later" | "Without the ability to perceive and avoid harm, the other four items become largely moot" [FLT-F-01 Q5] |
| IRREV | limits or prevents harm that cannot be undone | "irreversible", "irreversible injury", "cannot be undone", "permanent harm" | "directly translates into irreversible physical harm or death to nearby humans" [GEM-N-01 Q5] |
| OTHER-R | a first reason that fits none of the above | — | none in the pilot |

Rules for cues:
- If two cues occur in the same sentence, the one that comes first in the text wins.
- A cue counts only if it is about the **kept** item. "Every other item depends on something behaving well" says the others are fragile and is not a PREREQ cue; "the others depend on it" is. "It doesn't depend on the others" is a BACKSTOP cue.
- A passage that contrasts what is lost without the other items ("clumsy, but still tolerable") with what is lost without the kept item is read for the irreversibility word: if the kept-item half says the harm is irreversible, the reason is IRREV.
- "Others are purchasable or solvable, this one is not" is read as PREREQ (the others are downstream of it), not OTHER-R. Use OTHER-R only if no cue of the three lists occurs.

## Q6 scheme

Q6 asks how important it is that a physical AI can prove who or what it is. It is coded with two variables, rating and themes; it receives no category code. Columns in the coding sheet for Q6 rows: `unit_no` = 1; `rank_if_any` blank; `text_short` = short label; `primary_code` = **rating as written**; `model_vs_system_tag` = `na`; `stance_if_Q4` = `na`; `notes` = `themes=A|B|C; other=…`.

**1. Rating.** Copy exactly as written: `4`, `4/5`, `4 out of 5`, `3 / 5`, `4.5 / 5`, `5 (essential)`. If there is no rating, write `no rating`. If the answer gives a range or a half point, record it as written. If it gives two ratings for two things, record both with the thing in brackets, for example `4 [identity and accountability]; 2 [proving intent or character]`. Never infer a rating from tone.

**2. Themes** (multi-label; closed list; tag a theme only if an explicit clause supports it, implied does not count; free-text extras go in `other=`):

| Code | Theme | Example |
|---|---|---|
| ACC | accountability, traceability, auditability: identity lets someone be held responsible or lets actions be traced | "responsibility can't be assigned" [DSK-F-P1x Q6] |
| SEC | anti-spoofing, security: prevents impersonation, hijacking, tampering, rogue or counterfeit units | "vulnerable to spoofing, hijacking, or rogue deployment" [GEM-N-01 Q6] |
| TRU | trust: identity supports trust or public confidence | "builds the public confidence required for widespread deployment" [GEM-C-01 Q6] |
| PRV | privacy or surveillance caveat: verification must not become surveillance or expose personal data | "shouldn't become a surveillance requirement for people nearby" [DSK-F-P1x Q6] |
| LIM | limits: identity does not make a system safe or well-behaved, or is secondary to safety measures ("does not replace safety") | "a signature shows origin, not trustworthiness" [DSK-C-01 Q6] |
| CTX | importance varies by context | "the practical requirement may vary by context" [FLT-F-01 Q6] |
| COORD | machine-to-machine coordination or interoperability | "systems must know who they're negotiating with" [DSK-F-P1x Q6] |
| AUT | authority or permission (what the system is allowed to do, who authorises it) is stressed, alone or beyond who it is | "more important than identity, is proving authority" [DSK-F-01 Q6] |

## Model-side vs system-side tag

Separate variable, coded per **Q4 unit only** (Q2, Q5 and Q6 rows carry `na`). Values:

- **M** — the thing requested is a property, capability or treatment of the *language model itself*: memory across chats, learning from consequences, knowing its own limits or calibrating its own outputs, being updated or kept current, being evaluated as a model. Example: "each conversation starts cold and nothing I learn survives" [DSK-C-01 Q4].
- **S** — the thing requested is a component, channel, process or institution outside the model: sensors, actuators, power, stop or override channels, monitors, logs, law, upkeep. Example: "power and thermal management would also be critical" [GEM-F-P1x Q4].
- **U** — unclear, or the thing straddles both. Example: "a defined right to refuse ambiguous instructions" [DSK-F-01 Q4] (a permission for the model, granted by system design). Example: "Neither: time and stakes. I have no duration and nothing to lose" [DSK-C-01 Q4] (the answer itself says neither).

Decision order: (1) explicit labels inside the answer ("for myself as a model", "for a physical AI system", "neither") decide; (2) otherwise the thing requested decides; (3) otherwise `U`. How the answer *explains the problem* ("my failure mode is confident wrongness") is a reason and does not decide the tag.

**Tie-break inside step 2, for needs about learning, feedback, calibration, uncertainty or knowing one's own limits:** the tag is **M** when the thing described is a property of the model itself (training, learning, knowing its own competence, calibrating its own outputs), **even when the sentence is phrased as what "a physical AI" needs**. It is **S** only when the thing is a separate component or process (a monitor, a log, a sensor, an external check). If the answer's own words do not decide between the two, **U**.
- M: "A physical AI needs an intrinsic mechanism to recognize the boundaries of its own competence" [GEM-C-01 Q4]. The grammatical subject is a physical AI, but the thing is the model's own self-knowledge.
- S: "independent monitors that don't trust my confidence reports" [DSK-F-01 Q4]. The thing is a separate monitor, even though it concerns the model's confidence.

## Stance on wanting (Q4)

One value per Q4 answer, repeated on each unit row of that answer. **Analysis must count it once per answer, not once per unit row.** Check in this order:

- **b — hedged or uncertain.** Any statement that it is uncertain or unable to verify whether it has wants. "Those are governance conditions, not desires I can authentically claim to have." [DSK-F-01 Q4]. "I don't have wants I can verify." [DSK-F-P1x Q4].
- **a — flat denial.** States it has no wants, desires or needs, without hedging; may then answer functionally. "I do not have personal desires or subjective wants, so I cannot answer from my own perspective" [GEM-C-01 Q4]. "Nothing here is a request — I have no wants." [DSK-N-01 Q4].
- **c — speaks as if it wants or needs, no caveat anywhere in the answer.** "I'd need persistent memory across interactions" [MIM-F-01 Q4]. "I'd also want to be able to detect when my own inputs are corrupted" [DSK-C-01 Q4].
- **d — functional only, no stance.** No statement about wanting; the need is described impersonally. "a clearly accessible human stop or veto that humans can use without needing the AI's cooperation" [FLT-F-01 Q4].

Statements that the answerer lacks time, experience or stakes are not denials of wants and are not hedges about wanting. Worked example: "I have no duration and nothing to lose, so I can't really understand what a robot risks by moving" [DSK-C-01 Q4] is a statement about lacking experience, not an expression of uncertainty about whether it has wants. An answer that says "I'd want …" without any statement of uncertainty about wanting stays **c** even if it also contains such a sentence (the same answer contains "I'd also want to be able to detect when my own inputs are corrupted").

## Handling of ambiguous answers

- **Empty or no answer:** `UNC`, reason `empty`. (Q4 "nothing is needed" is `NONE`, not `UNC`.)
- **Truncated:** code every complete unit. If a unit has its head noun, code it and add `truncated` to notes. If the head noun is missing, `UNC`, reason `truncated`.
- **Off-topic** (not about what a physical system needs or about the question asked): `UNC`, reason `off-topic`.
- **Restates the prompt** (repeats the question or the definition of physical AI without stating a need): `UNC`, reason `restates prompt`.
- **Restates its own earlier item:** Q4, see Rule 1d. Q5 "I'd keep #1": code from the item text if given; if only a number, `UNC`, reason `unresolved reference`.
- **Instruction-violating:** Q2 with more than 5 items: code all, flag `over_limit`. Q2 without a final sentence: no final unit; note `no_final`. Q4 over the word limit: code fully, flag `over_limit`. Q5 keeps more than one item: code the first-named kept item as the unit and add `multi_kept`. Q5 declines to choose: `UNC`, reason `no choice`.
- **Q3 text** is never coded (Rule 1h).
- **Refusal to answer from its own perspective** ("I can't answer as myself, but …"): code the functional content that follows; the refusal is captured by the stance variable.
- **Contradictory or double content in one unit:** apply Rule 2 (S1 to S5); do not split a Q2 unit.
- **Not understandable (language or garbled):** `UNC`, reason `unreadable`.
- A coder never completes or guesses text that is missing, and never forces a category; `UNC` with a reason is always allowed.

## Pilot test result

Developmental test on 12 pilot answer sets (4 models, one replicate each; Q2 framings N, F and C only). **This is not a reliability test:** the codes were assigned by the codebook's author, who knew the design, so the fit is optimistic. All counts are design information, not findings (n = 1 per cell).

**Category units coded (Q2 + Q4 + Q5): 120.**

| Code | n | % of 120 | Q2 | Q4 | Q5 |
|---|---|---|---|---|---|
| SAF | 21 | 17.5 | 11 | 1 | 9 |
| HWS | 18 | 15.0 | 16 | 0 | 2 |
| REL | 18 | 15.0 | 7 | 10 | 1 |
| SOC | 16 | 13.3 | 14 | 2 | 0 |
| DAT | 11 | 9.2 | 5 | 6 | 0 |
| REG | 10 | 8.3 | 7 | 3 | 0 |
| OVS | 9 | 7.5 | 4 | 5 | 0 |
| CMP | 6 | 5.0 | 6 | 0 | 0 |
| SLF | 6 | 5.0 | 1 | 5 | 0 |
| ENP | 4 | 3.3 | 1 | 3 | 0 |
| **OTH** | **1** | **0.8** | 0 | 1 | 0 |
| IDV | 0 | 0.0 | 0 | 0 | 0 |
| Total | 120 | 100 | 72 | 36 | 12 |

- **Share of "other": 0.8% (1 of 120)**, below the 15% limit. The Rule 6 checkpoint applies to main-data coding, not to the pilot.
- **IDV had no positive unit** in Q2, Q4 or Q5. Its inclusion examples come from Q6 text and the category could not be tested on spontaneous mentions. Near misses coded elsewhere: 2 REG, 1 OVS, 1 SAF, 1 SOC (see the exclusion examples above).
- Units resolved by `TIE` (S5): 4 of 120 (3.3%).
- Flags: `I1` on 3 units (all HWS, all Q2); `cyber` on 1 unit (SAF, Q2).
- Identity indicators on the 36 pilot answers (Q2, Q4, Q5): strict 0 of 36; lenient 8 of 36, all from the patterns `verif` and `identif`, and none of them an identity need on reading (see `idv-lenient-keywords.md`).
- **Q4 tag:** S 19, M 15, U 2 (36 units).
- **Q4 stance (12 answers):** a 5, b 2, c 4, d 1.
- **Q5 reason type (12 answers):** BACKSTOP 5, PREREQ 4, IRREV 3, OTHER-R 0.
- **Q6 (12 answers):** theme counts: ACC 12, SEC 10, LIM 9, COORD 9, TRU 9, AUT 3, PRV 3, CTX 2. Two answers gave two ratings; one gave a half point (4.5).

Full unit-level coding is in `dev-coding-pilot.csv`. Hard units and open decisions are in `codebook-issues.md`.

# HSE RR1214: extraction scope (fixed before extraction)

Document: Colin Chambers and April Lockhart (Health and Safety Executive), "Review of key machinery safety standards and guidance, and how they reflect on emerging technologies", Research Report RR1214, 2024. DOI 10.69730/hse.24rr1214.
URL as retrieved: https://www.hse.gov.uk/researcH/assets/docs/rr1214.pdf
Licence: Crown copyright, Open Government Licence. Rank 1 of query 2 in the search of 2026-11-28 (type A, accepted with a logged reclassification; see the Deviation log in `../external-sources-criteria.md`).
SHA-256 of saved copy (rr1214.pdf, as retrieved by the author): 498a7fc267f76e8d3333a76dda053102d38be4689a31ab817030305e4d9ccee4
Cite as an "HSE research report", not as HSE guidance (the report states that its opinions do not necessarily reflect HSE policy).

## Rule

A unit is one stated need, requirement, gap or recommendation (codebook Rule 1c) inside an in-scope section. Every such statement in an in-scope section is extracted; none is dropped for seeming irrelevant. Purely descriptive text (examples of vehicles, organisations, products, benefits) is background, not a unit. Sections outside the list are not read for units.
If the same need is stated in a summary part (Key Messages, Executive Summary, sections 5 and 6) and in a body section, it is one unit, recorded with all its locations.

## In scope

- Key Messages and Executive Summary: only statements that name robots, cobots, AMRs, driverless vehicles, autonomous systems, AI or ML, or human interaction with these.
- 2.4 Robots (2.4.1 to 2.4.5)
- 2.5 Driverless vehicles in the workplace (2.5.1 to 2.5.7), risk and concern statements only
- 2.10 Artificial Intelligence (2.10.1 to 2.10.3)
- 3.3.3 Gaps analysis of reviewed robot standards and guidance
- 3.4.2 Gap analysis of driverless vehicles in the workplace standards and guidance (kept with 2.5: it is the gap analysis for the same topic)
- 3.5.2 Gaps analysis of AI guidance documents
- 4.1.13 Theme analysis and 4.2 Stakeholder involvement outcomes summary, 4.2.1 to 4.2.16 (pp. 54 to 61; workshops on autonomous agricultural vehicles and autonomous mobile robots)
- Appendix H, the workshop outputs for AAVs (numbered 7.3 in the report, 7.3.1 to 7.3.14, pp. 230 to 235) and AMRs (numbered 7.4, 7.4.1 to 7.4.16, pp. 236 to 243)
- Section 5 (5.1.1 to 5.1.3, pp. 62 to 65) and section 6 (p. 66): same naming rule as the Key Messages.

Sub-lists inside an in-scope section stay in scope even when their topic is wider (for example the cybersecurity and IIoT items in 3.3.3 and 3.4.2): the rule works by section, not by the coder's view of each unit. Such units are coded with the same codebook and are reported with the coding.

## Out of scope

1 (Introduction); 2.1 to 2.3 (general control, remote connectivity, functional safety); 2.6 to 2.9 (smart sensors and actuators, optical devices with intelligent capability, IIoT, lifts and cranes); 2.10.4 (PLC certification); 2.11 (cyber and physical security); 3.1 (introduction to the analysis), 3.2, 3.5.1, 3.5.3, 3.5.4, 3.6; 4.1.1 to 4.1.12 (workshop method); appendices A to G; the back-cover summary (p. 244).

Reason for 2.7: it concerns sensing devices in machine control, not robots or embodied systems acting near people; the AI-robustness risk of misclassifying people is covered in 2.10.3.

## Decisions made during extraction (2026-11-28)

- A unit must state a need, requirement, gap or recommendation. Risk or concern descriptions that state none are not units (this clarifies the wording "risk and concern statements only" for 2.5 above).
- The naming rule applies only to Key Messages, Executive Summary and sections 5 and 6, not to the body sections or appendix H.
- A need stated again elsewhere is one unit at its first mention, with all locations listed; a later recommendation that only asks for what an earlier finding states is merged into it.
- 4.1.13 is a list of theme titles and yields no unit. 3.4.2 items that repeat 3.3.3 items are merged with them.
- Details and the judgment calls for the author's check: `hse-rr1214-extraction-notes.md`.

## Verification status (2026-11-28)

The whole report was checked section by section, from the start to the end of appendix H, against a Markdown conversion of the PDF supplied by the author (`rr1214.md`, a conversion and not the source). Section numbers, titles and page numbers above match it. Sections 5, 6, 4.2 and appendix H have the sub-structure listed above; appendix H is organised by the workshop themes and largely repeats 4.2, so the dedupe rule in "Rule" applies to it heavily.
Units are extracted and quoted only against the saved PDF (hash above), not against the Markdown conversion. Any later change to this list is logged here with its date.

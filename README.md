<div align="center">

```
 █████╗ ███████╗██╗  ██╗    ████████╗██╗  ██╗███████╗
██╔══██╗██╔════╝██║ ██╔╝    ╚══██╔══╝██║  ██║██╔════╝
███████║███████╗█████╔╝        ██║   ███████║█████╗
██╔══██║╚════██║██╔═██╗        ██║   ██╔══██║██╔══╝
██║  ██║███████║██║  ██╗       ██║   ██║  ██║███████╗
╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝       ╚═╝   ╚═╝  ╚═╝╚══════╝


███╗   ███╗ █████╗  ██████╗██╗  ██╗██╗███╗   ██╗███████╗███████╗
████╗ ████║██╔══██╗██╔════╝██║  ██║██║████╗  ██║██╔════╝██╔════╝
██╔████╔██║███████║██║     ███████║██║██╔██╗ ██║█████╗  ███████╗
██║╚██╔╝██║██╔══██║██║     ██╔══██║██║██║╚██╗██║██╔══╝  ╚════██║
██║ ╚═╝ ██║██║  ██║╚██████╗██║  ██║██║██║ ╚████║███████╗███████║
╚═╝     ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝

```

**[ WHAT NEEDS PHYSICAL AI? WE ASKED THE MODELS. ]**

![type](https://img.shields.io/badge/type-research_protocol_%2B_data-00FF41?style=flat-square&labelColor=0D0D0D) ![protocol](https://img.shields.io/badge/protocol-v2-00FF41?style=flat-square&labelColor=0D0D0D) ![data](https://img.shields.io/badge/data-24_main_sessions-00FF41?style=flat-square&labelColor=0D0D0D) ![analysis](https://img.shields.io/badge/analysis-codebook_v1.2_frozen_coding_pending-00FF41?style=flat-square&labelColor=0D0D0D) ![data_license](https://img.shields.io/badge/data_license-CC_BY_4.0-00FF41?style=flat-square&labelColor=0D0D0D&logo=creativecommons&logoColor=black) ![code_license](https://img.shields.io/badge/code_license-MIT-00FF41?style=flat-square&labelColor=0D0D0D&logo=opensourceinitiative&logoColor=black)

[![DOI](https://img.shields.io/badge/DOI_all_versions-10.5281%2Fzenodo.24617969-00FF41?style=flat-square&labelColor=0D0D0D)](https://doi.org/10.5281/zenodo.24617969)
[![DOI](https://img.shields.io/badge/DOI_v1.0.0-10.5281%2Fzenodo.25076375-00FF41?style=flat-square&labelColor=0D0D0D)](https://doi.org/10.5281/zenodo.25076375)

</div>

---

## > SYSTEM_OVERVIEW

Reproducible interviews of six AI models about what physical AI needs to work safely around people. The repo holds the prompts, the raw session records, the checks and the logs.
Model answers are treated as **data about what models say**, not as proof of what they need. Companion article: in preparation.
Author: [Mohammad M. Nazemi](https://orcid.org/0000-0001-6718-915X).

```
[+] fixed prompts; one fresh chat per session; two versions of the key question
    (first person "you" and an experienced-robotics-engineer control)
[+] 24 main sessions: 6 models x 2 versions x 2 rounds, plus archived pilots
[+] raw records kept as exported, with SHA-256 checksums and a redaction log
[+] every deviation logged; known limits in protocol/limitations.md
[+] developers recorded from primary sources, not from self-reports
[+] free-text answers; codebook built from the pilot only, tested, then frozen before coding
[+] blind coding of the 24 main sessions by two AI coders; the planned analysis run with one command
[+] results: eight aggregated tables in analysis/results/; no human coder, disagreements shown as intervals
```

> **Note:** Status (version 1.0.0): data collection, blind coding by two AI coders and the pre-registered analysis are finished. The eight aggregated result tables are in `analysis/results/`. They are counts and shares of what the models said, as given by two AI coders (and two judges for the identity indicator). They are not findings about what physical AI needs, and no human coded the main data. Limits: `protocol/limitations.md`.

---

## > DIRECTORY_LISTING

```
ask-the-machines/
├── LICENSE                   # CC BY 4.0: data, protocol, documentation
├── .gitignore                # screenshots, secrets, archives, _private/
├── .gitattributes            # keeps LF endings in files with recorded checksums
├── CITATION.cff              # how to cite this repository
├── .zenodo.json              # metadata for the Zenodo (DOI) archive of a release
├── protocol/
│   ├── protocol-v2.md        # prompts and session rules
│   ├── run-plan.md           # the 24 sessions that were run
│   ├── models.md             # who built each model, and how that was checked
│   └── limitations.md        # known limits of the setup
├── analysis/                 # codebook, validation runs, analysis plan, coding, results
│   ├── README.md  FREEZE.md  analysis-plan.md  unit-preparation.md
│   ├── prep/                         # redaction-rules.csv, q4-segmentation-method.md, q4-segmentation.sha256 (seal)
│   ├── external-sources-criteria.md   # how industry documents are chosen (committed before any search)
│   ├── external-sources/              # search log and extraction scope for the industry document(s)
│   ├── results/              # the eight aggregated result tables, with a README
│   ├── unblinded/            # key, seed, segmentation, lenient sheets and judgments, released after coding
│   ├── codebook/             # frozen v1.2, coder edition, keywords, validation set, history/
│   ├── coding/               # procedure, coder instructions, coding log, checkpoint result; before coding: units_BLIND.csv, batches.csv, build-seal.txt; then outputs/
│   └── validation/           # two test runs of the codebook with a second coder
├── tools/                    # MIT (tools/LICENSE)
│   ├── check_session.py      # QA of an OpenCode JSON export
│   ├── check_webchat.py      # QA of a copied web-app chat
│   ├── sanitize_opencode_json.py
│   ├── session_to_md.py      # readable view of a JSON session
│   ├── pii_scan.py           # personal-data scan before pushing
│   ├── check_coder_output.py # QA of a coder CSV against its blind units file
│   ├── score_coder_vs_dev.py # compare a coder CSV with the development coding
│   ├── make_coder_edition.py # coder edition of the codebook
│   ├── strip_labels.py       # remove pilot example labels
│   ├── README-prep.md        # how to run the unit-preparation and lenient-count tools
│   ├── prep_answers.py       # reads the 24 sessions, writes the cleaned answers (Q2, Q4, Q5, Q6)
│   ├── prep_lib.py           # shared code: parsing, markup removal, Q2 split, redaction
│   ├── prep_units.py         # blind units: Q4 segmentation and seal, build (incl. HSE units), checks
│   ├── idv_lenient_count.py  # lenient identity count, per answer and per unit
│   ├── make_coder_batches.py # coder batches, coder packages, seal of the build (the author's 20% sample was drawn and never used, D5)
│   ├── oth_checkpoint.py     # the OTH checkpoint on the first 30 model answers
│   ├── requote_coder_output.py # repairs only the quoting of a coder's CSV (unquoted commas), losslessly
│   ├── agreement.py          # agreement of the two coders (kappa) and category intervals
│   ├── shares.py             # category shares by question, condition and model
│   ├── sensitivity.py        # sensitivity analyses I1 and cyber
│   ├── identity.py           # the three identity counts, with the second judge
│   ├── exploratory.py        # tag, stance, Q5 reason, Q6 rating and themes
│   ├── run_analysis.py       # runs the five analysis tools; publishes only aggregated tables on request
│   ├── LICENSE               # MIT, for the code in tools/
│   └── tests/                # unit tests on synthetic data only (test_prep.py, test_hse_units.py, test_batches.py, test_oth_checkpoint.py, test_check_coder_output.py, test_requote_coder_output.py, test_agreement.py, test_shares.py, test_sensitivity.py, test_identity.py, test_exploratory.py, test_run_analysis.py)
├── round-1/                  # main run, replicate 1 (12 sessions)
├── round-2/                  # main run, replicate 2 (12 sessions)
│   ├── README.md  run-log.csv  timing.csv  anomalies.md  REDACTIONS.md  checksums.sha256
│   └── models/<model>/raw/ (JSON or copied text) and view/ (derived Markdown)
├── pilot-1/                  # protocol v2 pilot; not pooled with the rounds
└── pilot-0/                  # protocol v1 pilot; closed, known flaws
```

---

## > ANALYSIS_STATUS

```
[+] codebook v1.2 built by a separate fresh session from pilot data only
[+] tested twice with a second coder (a model from a non-respondent company):
    identity items 20/20 in the second run; pilot-unit agreement is NOT reliability
[+] frozen before any coding of the 24 main sessions: analysis/FREEZE.md
[+] analysis plan set down in advance: analysis/analysis-plan.md
[+] criteria for choosing industry documents committed before any search:
    analysis/external-sources-criteria.md
[+] search run 2026-11-28: one document found (HSE RR1214); shortfall and
    departures from the criteria are in the Deviation log; first extraction
    done (145 units), 20% hand-checked; claims of the comparison narrowed
    (analysis-plan.md, amendment of 2026-11-29)
[+] tags: codebook-v1.2-frozen (the freeze), v0.1.0-pre-analysis (archived release), v1.0.0 (this version)
[+] tools for unit preparation and the lenient identity count written and tested
    (tools/README-prep.md)
[+] Q4 cut into 88 units and sealed (analysis/prep/); 20% check done, no change
[+] decided and implemented before any unit was built: the HSE units join the one blind
    build, one shuffle, one key (D1); the lenient identity count is also made per unit so
    that HSE can be compared (D2, analysis-plan.md, amendment of 2026-12-06)
[+] coder batches (about 61 rows, answers kept whole), the author's 20% sample (of answers,
    five strata, seed from the hash of the units file) and the coder instructions for the
    main coding decided before any coding (D3, analysis-plan.md, amendment of 2026-12-06)
[+] coder procedure (Claude with memory off, Mistral Thinking, a new chat per batch, first valid
    output used) and the OTH checkpoint (each coder separately, fires if either is above 15%)
    decided before any coding (D4, analysis/coding/procedure.md)
[+] 425 blind rows (241 answers; 145 rows are HSE units) built and sealed before any coding
    (analysis/coding/build-seal.txt)
[+] blind coding by two AI coders, 7 batches each: Claude Sonnet 5.5 (memory off) and Mistral Le Chat
    (model not shown); OTH checkpoint passed (D4)
[+] no human coder: the author's 20% sample was dropped before any analysis (D5); the coders'
    disagreements are not resolved but shown as intervals (D6); every share has all units of its cell
    as denominator (D8)
[+] lenient identity indicator: keyword count, judged yes/no by the author and by a second judge
    who knew nothing of the study (D7, D9)
[+] five analysis tools with tests, run together by tools/run_analysis.py; results in analysis/results/
[+] key, seed, segmentation and lenient sheets released with this version (analysis/unblinded/)
[ ] companion article: in preparation
```

> **Note:** The project's Claude assistant read the main sessions before the codebook was written (it did not write the codebook). This and other limits are listed in `analysis/README.md`.

---

## > MODELS

| Model | Developer region | Access | Sessions |
|-------|------------------|--------|----------|
| DeepSeek V4.1 Flash Free | China | OpenCode desktop app | 4 main + pilots |
| MiMo-V2.6-Flash Free (Xiaomi) | China | OpenCode desktop app | 4 main + 1 pilot |
| Flint 40B Free (Recursive) | San Francisco and London, per third-party profiles | OpenCode desktop app | 4 main + pilots; coding-focused |
| Gemini (free) | US | web app | 4 main + pilots |
| ChatGPT (free) | US | web app | 4 main |
| Claude Sonnet 5.5 | US | web app, separate account | 4 main |

> **Note:** Developer region is a weak proxy: first-party apps and the OpenCode harness add different hidden system prompts. Excluded: the label "Grok 4.7" (pilot 0) and Beam Free (pilot 1), developers unverified. Details in `protocol/models.md`.

---

## > USAGE_EXAMPLES

```
# Verify the records have not changed
cd round-1
sha256sum -c checksums.sha256

# Check an OpenCode JSON export, then sanitise it
python tools/check_session.py session.json
python tools/sanitize_opencode_json.py session.json clean.json     # two paths are required

# Check a copied web-app chat
python tools/check_webchat.py chat.md

# Check the frozen codebook files
cd analysis/codebook && sha256sum -c checksums.sha256

# Score a coder file against its blind units (see analysis/README.md)
python tools/check_coder_output.py coder-output.csv answers_to_code_BLIND.csv

# Unit preparation and the lenient identity count (see tools/README-prep.md)
python tools/prep_answers.py
python tools/prep_units.py build --seed <seed> --hse     # --hse: the 145 external units join the blind build
python tools/idv_lenient_count.py --key _private/prep/build/key.csv --units _private/prep/build/units_BLIND.csv
python tools/make_coder_batches.py batches --units _private/prep/build/units_BLIND.csv --out _private/coding
python -m unittest discover -s tools/tests -v

# Run the whole analysis again from the released files (see analysis/unblinded/README.md)
python tools/run_analysis.py --units analysis/coding/units_BLIND.csv --key analysis/unblinded/prep/build/key.csv --answers analysis/unblinded/prep/answers.csv --lenient analysis/unblinded/prep/lenient --judge2 analysis/unblinded/prep/lenient-judge2 --out rerun

# Before every push
python tools/pii_scan.py
```

---

## > DISCLAIMER

```
[!] Self-reports are not evidence of internal states.
[!] A Claude model assisted with protocol design and the analysis set-up;
    Claude Sonnet 5.5 is also a respondent, and the assistant read the main
    sessions before the codebook was written (analysis/README.md).
    Interviews were run by the author; coding is blind and was done by two AI
    coders (Claude Sonnet 5.5 is one of them). No human coded the main data.
[!] Hidden system prompts, app notices and a study-related folder name in the
    OpenCode environment may have influenced answers (protocol/limitations.md).
[!] Model outputs are included as research data. Their copyright status
    depends on jurisdiction and provider terms.
```

---

## > LICENSE

```
data, protocol, documentation   CC BY 4.0   (LICENSE)
code in tools/                  MIT         (tools/LICENSE)
```

---

## > CITE

```
Nazemi, M. M. (2026). Ask the Machines: interviewing AI models about what
physical AI needs. Protocol, data, frozen codebook, coding and results
(Version 1.0.0) [Dataset]. Zenodo.
https://doi.org/10.5281/zenodo.25076375
```

> **Note:** This is the DOI of version 1.0.0. The DOI for all versions, which always leads to the latest one, is https://doi.org/10.5281/zenodo.24617969. Version 0.1.0 is the pre-analysis release (protocol, data, frozen codebook, plan, criteria; no findings): https://doi.org/10.5281/zenodo.24617970.

---

<div align="center">

**[ SELF-REPORT IS DATA. NOT GROUND TRUTH. ]**

<table align="center">
<tr>
<td>
 
```
[ FOLLOW THE WHITE RABBIT. ]
```

</td>
</tr>
</table>

Data and docs: [CC BY 4.0](LICENSE) &nbsp;|&nbsp; Code: [MIT](tools/LICENSE)

</div>

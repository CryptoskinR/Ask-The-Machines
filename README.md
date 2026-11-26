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

![type](https://img.shields.io/badge/type-research_protocol_%2B_data-00FF41?style=flat-square&labelColor=0D0D0D) ![protocol](https://img.shields.io/badge/protocol-v2-00FF41?style=flat-square&labelColor=0D0D0D) ![data](https://img.shields.io/badge/data-24_main_sessions-00FF41?style=flat-square&labelColor=0D0D0D) ![analysis](https://img.shields.io/badge/analysis-blind_coding_pending-00FF41?style=flat-square&labelColor=0D0D0D) ![data_license](https://img.shields.io/badge/data_license-CC_BY_4.0-00FF41?style=flat-square&labelColor=0D0D0D&logo=creativecommons&logoColor=black) ![code_license](https://img.shields.io/badge/code_license-MIT-00FF41?style=flat-square&labelColor=0D0D0D&logo=opensourceinitiative&logoColor=black)

</div>

---

## > SYSTEM_OVERVIEW

Reproducible interviews of six AI models about what physical AI needs to work safely around people. The repo holds the prompts, the raw session records, the checks and the logs.
Model answers are treated as **data about what models say**, not as proof of what they need. Companion article: in preparation.

```
[+] fixed prompts; one fresh chat per session; two versions of the key question
    (first person "you" and an experienced-robotics-engineer control)
[+] 24 main sessions: 6 models x 2 versions x 2 rounds, plus archived pilots
[+] raw records kept as exported, with SHA-256 checksums and a redaction log
[+] every deviation logged; known limits in protocol/limitations.md
[+] developers recorded from primary sources, not from self-reports
[+] free-text answers; categories derived afterwards and coded blind (next step)
```

> **Note:** Status: data collection finished, analysis not started. Nothing in this repo is a finding yet; answers are coded only after a codebook is frozen.

---

## > DIRECTORY_LISTING

```
ask-the-machines/
├── LICENSE                   # CC BY 4.0: data, protocol, documentation
├── .gitignore                # screenshots, secrets, archives, _private/
├── protocol/
│   ├── protocol-v2.md        # prompts and session rules
│   ├── run-plan.md           # the 24 sessions that were run
│   ├── models.md             # who built each model, and how that was checked
│   └── limitations.md        # known limits of the setup
├── tools/                    # MIT (tools/LICENSE)
│   ├── check_session.py      # QA of an OpenCode JSON export
│   ├── check_webchat.py      # QA of a copied web-app chat
│   ├── sanitize_opencode_json.py
│   ├── session_to_md.py      # readable view of a JSON session
│   └── pii_scan.py           # personal-data scan before pushing
├── round-1/                  # main run, replicate 1 (12 sessions)
├── round-2/                  # main run, replicate 2 (12 sessions)
│   ├── run-log.csv  timing.csv  anomalies.md  REDACTIONS.md  checksums.sha256
│   └── models/<model>/raw/ (JSON or copied text) and view/ (derived Markdown)
├── pilot-1/                  # protocol v2 pilot; not pooled with the rounds
└── pilot-0/                  # protocol v1 pilot; closed, known flaws
```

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

# Before every push
python tools/pii_scan.py
```

---

## > DISCLAIMER

```
[!] Self-reports are not evidence of internal states.
[!] A Claude model assisted with protocol design and will assist with
    analysis; Claude Sonnet 5.5 is also a respondent. Interviews were run by
    the author; coding is blind with a second coder.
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

<table align="center">
<tr>
<td>
 
```
[ FOLLOW THE WHITE RABBIT. ]
```

</td>
</tr>
</table>

<div align="center">

**[ SELF-REPORT IS DATA. NOT GROUND TRUTH. ]**

Data and docs: [CC BY 4.0](LICENSE) &nbsp;|&nbsp; Code: [MIT](tools/LICENSE)

</div>

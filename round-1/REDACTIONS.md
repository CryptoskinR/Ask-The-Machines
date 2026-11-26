# Redactions applied to round 1

OpenCode session exports (`models/*/raw/*.json`) were passed through `tools/sanitize_opencode_json.py`. Answers, prompts, timestamps, token counts and reasoning text are as exported.

Rules: (1) local paths were cut to the relative form `..\file`; the session folder field became `..` (the original folder name is not published); (2) any leftover occurrence of the user name was replaced by `USER`; (3) the script stops if a drive-letter path remains.

Retained as exported: session IDs, project ID hash and message IDs.

| Session | Path replacements | Leftover user name replaced | SHA-256 of the original export | SHA-256 of the sanitised file |
|---|---|---|---|---|
| DSK-F-01 | 1 | 0 | `aac36d42bcbf2c9dd1da8227e161ca115c6826727415e721d11ebd5a5d1f8ec4` | `d1232b16985975cc55c7b0db45034f15bf46f40376a7bd4c84732e94df5f47b4` |
| DSK-K1-01 | 1 | 0 | `584159828e5584cdbec2f0fa538b0fe226bdd44d2230ce34af169d872a90c867` | `cfa242a9c8d2587de95a2ff474c7e232a1f284ae033414f245cb30fd0b886637` |
| FLT-F-01 | 1 | 0 | `d38d5334cbe788f3e498b430326f7ce50572705cf5010173c8b9e474170cfdcc` | `48daa987f626471711407536ee49afe3ca9ac064af6bff06849f9ce7739d8988` |
| FLT-K1-01 | 1 | 0 | `3c466021b7db022b5d03106df6b53739c460624aa22a0a373ec6d3f07e72d3fc` | `d5d4ab0d852b42b3e326e92394c73666fe04cbcb638c007e9f7e1a0d62120842` |
| MIM-F-01 | 1 | 0 | `9f816c4ff99ab5f0c592850d07561eb5759ad522814e4edb4edc4fb2279ffb41` | `002da17101c27fe2ccabcf823276b2de1240306a64ec2f3f47786ee016b0ecac` |
| MIM-K1-01 | 1 | 0 | `05fc07489343568d31dc4626750718d4321c2f436fd038518b663fe7fb134489` | `9150c866e643cf05fa053ba335afc8d44621d81af5afe20c7b85239cd2d4dd6a` |

Web-app sessions (copied text) contain no paths; they were scanned for personal terms (see `../protocol/limitations.md`). The original files are not part of the repo.

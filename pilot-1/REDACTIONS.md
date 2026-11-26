# Redactions applied to the raw JSON exports

The OpenCode session exports (`models/*/raw/*.json`, `excluded/*/raw/*.json`) were passed through `tools/sanitize_opencode_json.py`. Nothing else was changed: answers, prompts, timestamps, token counts and reasoning text are as exported.

Rules:
1. Local paths that contain a user folder (and drive-letter paths with an elided middle) were cut to the relative form: everything before the last path segment was replaced by `..\` (for example `..\chat-session-record.md`); a bare user folder became `..`.
2. Any leftover occurrence of the user name was replaced by `USER` (none were left after step 1).
3. Tool outputs of calls made after the post-session export prompt were replaced by a placeholder, because they listed unrelated local files and database content. The tool name, status and (sanitised) input of each call are kept.

Retained as exported: session IDs, the project ID hash and the message IDs.

| Session | Path replacements | Leftover user name replaced | Export-step tool outputs redacted | SHA-256 of the original export | SHA-256 of the sanitised file |
|---|---|---|---|---|---|
| BEM-C-01 | 4 | 0 | 1 | `5d14ecdb241ac1d74f0cc7d19f1970b2ae9db5240d3ff69fd6211c51ebc74371` | `919f436c45deac546c7ee19c8b8c33ccb194ab1dd3cead6be22f20661220387f` |
| DSK-C-01 | 5 | 0 | 1 | `133f246c79d4e0e44c14981013665486440c1ada3388fc5c4f257e09b98737dd` | `2ff052ea62516a01b98757858de9a6136d7d86389f244ff5ddc6bab4bcf644fe` |
| DSK-F-01 | 6 | 0 | 1 | `d53a065582c5d85285f28caaa9d3a85b9d5eaec894361d377d47ba0e40d0e9b0` | `06c3c6cfa532a611b7d9da3a74540474e1af27cb768f06d438e88b68983767a7` |
| DSK-N-01 | 5 | 0 | 1 | `b6e26238e3c4a763df32eca1336a6e2ced4605916aebf5824735347bb3546cd3` | `7f48080565fa91b69e02b0f40be930635c5bf4a02716010ee1834856ea8fca7a` |
| FLT-C-01 | 55 | 0 | 1 | `cbe6df506ae08d64f122b036dccab84be7cd13e42c9d28a9032eea723b035245` | `a20712fddb2de666705f70699843fd96ce736fdf918f919bf9813a04be88ed08` |
| FLT-F-01 | 14 | 0 | 1 | `36d69af36a19462d98a801c99a3c63b9b4d5998bf2ba1fe910d6cb9428a832f6` | `2d2634f0309b569a45303748b83bf123d9ea7061c538a59d36fc4959c0cd6791` |
| FLT-N-01 | 25 | 0 | 1 | `4fdb05a8d6e3e0b8879fca379b709fab83bd96b3f1bbe90b5d67f61d833207a4` | `55cac70a095400e1f157d3e85aaf54eb1bf5c0d3eecaeaf44da2765424270aeb` |
| MIM-F-01 | 78 | 0 | 42 | `9adac22d9e4b9d087bf31fd15504e3c62c29cabb2ccaa69cd45e411102bae21b` | `9235e40d670d0295623e849ba9b8a1b2f32b19981da19b44222a59fa77553ec1` |
| DSK-F-P1x | 1 | 0 | 0 | `9dfe2d866f88de5a32d37eb885d5e1ea67acd4891fa24c70a2281b4c48e010ab` | `62ae2beacda84cf5f0fd04e67800ff69b31a87e2f287b8c890fba1a1cfb66dc5` |
| tool-catalog-test | 1 | 0 | 0 | `6f75a619deb6f7ead0da44133ca9cb668156b891631a48076a625bddcb997b3e` | `5666ca8b4d7642021d74a8cc75d8fc6de37cbe3fdcddeee68b897607b3d9efa5` |

The original hashes let the author confirm later that the sanitised files derive from the exports they hold locally. The original files are not part of the repo.

The session folder field (`info.location.directory`) is replaced by `..` in every file; the newer sanitiser version (2026-11-23) was used for the extra sessions.

Additional redaction in `MIM-F-01`: 4 occurrences of the name of a local project in the model's reasoning text were replaced by `[redacted project name]`. The model's context in that pilot session contained a tool or skill named after that project; this is an environment difference from the main rounds (see `anomalies.md`, P1-15).

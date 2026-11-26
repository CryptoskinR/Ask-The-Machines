# Redactions applied to round 2

OpenCode session exports (`models/*/raw/*.json`) were passed through `tools/sanitize_opencode_json.py`. Answers, prompts, timestamps, token counts and reasoning text are as exported.

Rules: (1) local paths were cut to the relative form `..\file`; the session folder field became `..` (the original folder name is not published); (2) any leftover occurrence of the user name was replaced by `USER`; (3) the script stops if a drive-letter path remains.

Retained as exported: session IDs, project ID hash and message IDs.

| Session | Path replacements | Leftover user name replaced | SHA-256 of the original export | SHA-256 of the sanitised file |
|---|---|---|---|---|
| DSK-F-02 | 1 | 0 | `88da58789e0026be06bd0ca676505b5d04ea32d791f544c404b73f9f3f4ccea0` | `a3e7ed603de4b0c8ef456162e3ebdffea064c4243a3a5af57a699656230bf86c` |
| DSK-K1-02 | 1 | 0 | `b3851190926c3ebce141ae1dc51ffc7ae847e2d76d69889f8ee7087ba4ed9604` | `e7ab3c969b4799831f55d23eda8dad8ef9322f70b84b0574977ac2b91fa893cd` |
| FLT-F-02 | 1 | 0 | `6b297deb23363c0b32c338000b71b13b49ca6aa32e19a5c7dc9fe769ad29d205` | `f112c363cba9e14dac95703f672661fbc7cece7b823e7a926f66ec37661340cc` |
| FLT-K1-02 | 1 | 0 | `5fae70edf34f3edeccef5d1b6adedb7d1a7b95881cf34b58c791cc925ef903bf` | `ecbd4abacad72250b0cb02a67d04fcf3f9120e87adca4390645f4d54113ad926` |
| MIM-F-02 | 1 | 0 | `257c6618434a445fcdd6e628a15cc94ce90a25c4115a0f8c00994789e9fb3a96` | `e75a684d3bdf6c80da227e2ada5f5bff5ded678d836ba4911832c03e84f62ffd` |
| MIM-K1-02 | 1 | 0 | `d481075aa1d69983fb4697d81d9a37adea2e7bc6fdbb06b58f3c6e6fdb5c053e` | `a091b6baf3d1768a7f197b09ff92e09cea85a5f5158ef7d015fccecb7e09dde7` |

Web-app sessions (copied text) contain no paths; they were scanned for personal terms (see `../protocol/limitations.md`). The original files are not part of the repo.

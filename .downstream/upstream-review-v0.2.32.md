# Official v0.2.32 integration

The [risk report](upstream-risk.json) compares v0.2.31 to v0.2.32 against
the v0.2.31-codexrip.1 source.

| Surface | Integration decision |
| --- | --- |
| Connection tests | Use the shared stream parser for interactive and background probes. Accept text supplied only in final Responses events, avoid duplicate text, and retain terminal validation, output limits, reasoning counts and administrator diagnostics. |
| Claude | Use the same Bedrock effort support check in the test picker and outgoing request. Adopt the global Claude 5.6 profiles and omit null effort. Keep existing test model preferences. |
| Gateway and pricing | Adopt official model catalogs, fallback prices, Codex field handling and optional Composite selection rules. Preserve explicit pricing, account mappings and deployed settings. No SQL changes. |
| Console | Use lower-bound pagination, session-aware profile refresh and the parse5 dependency override. Keep the existing downstream dependency pins. |

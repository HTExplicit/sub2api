# Official v0.2.30 integration

The [risk report](upstream-risk.json) compares v0.2.28 to v0.2.30 against
the v0.2.28-codexrip.2 source. This includes v0.2.29.

| Surface | Integration decision |
| --- | --- |
| Gateway | Adopt official GPT-6.3, Codex cache prefixes, WebSocket IDs, disconnect billing, rate limits and model catalogs. Preserve the final-protocol prompt hooks and Pelican observation boundaries. |
| Accounts | Validate the relay service-tier flag in the existing asynchronous Codex import worker. Preserve HTTP 202, item errors and the selected batch targets. Keep the official standard API-key probes with administrator-supplied test prompts and effective effort. |
| Console | Keep password-gated key display and explicit protocol edits. Add independent reset windows and tier settings. Restrict cleanup filters to supported fields while keeping the downstream select anchors. |
| Build | Retain selective CI, the development guide and the pinned Alpine runtime. Use the same pinned Go 1.27.5 builder for all three images. |
| Data and defaults | No SQL migration changes. Retain deployment settings. Video bridging and the relay billing override remain opt-in. The official Anthropic non-stream disconnect wait defaults to 1800 seconds. |

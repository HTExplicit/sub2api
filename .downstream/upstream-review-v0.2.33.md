# Official v0.2.33 integration

The [risk report](upstream-risk.json) compares v0.2.32 to v0.2.33 against
the v0.2.32-codexrip.1 source.

| Surface | Integration decision |
| --- | --- |
| Gateway | Adopt upstream first-output failover, account-scoped history handling, stream diagnostics and transport cooldowns. Retain the observation guards on health and scheduling writes and restore the original client instructions in responses. Apply Gemini prompts after model-specific signature handling and skip token counts. |
| Console | Separate manual forced usage requests from passive refreshes. Retain per-account request ownership and cache keys. Use the existing credential update route for Google reauthorization and ignore stale responses. Keep one threshold override section and use upstream numeric inputs. |
| Policy and billing | Follow upstream non-image refusal counting with existing exclusions, allowlists and enforcement settings. Keep image safety events evidence-only. Adopt the Gemini search price and per-user Alpha Search limits without changing live configuration. |
| Data and tests | Keep both 254 migrations by full filename. The new constraint allows 8K usage and retains the video exemptions. Preserve local PostgreSQL test selection, configurable Redis image and upstream readiness checks. |

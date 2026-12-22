# Official v0.2.31 integration

The [risk report](upstream-risk.json) compares v0.2.30 to v0.2.31 against
the v0.2.30-codexrip.1 source.

| Surface | Integration decision |
| --- | --- |
| Process lifecycle | Use upstream worker drain and final cleanup. Stop account jobs and Pelican tasks with background work. Keep preview, audit and billing dependencies alive through request drain. Production upgrades still use the managed container channel. |
| Forwarding | Adopt upstream cache keys, field retries, video relay eligibility and client error handling. Finalize the downstream prompt once before the retry loop. Retain the requested model for Claude Beta policy checks and resolve test mappings once. |
| Console | Use System One model mappings, then configured allowed models, then the TypeSafe default. Keep list views read-only for quota resets. Propagate confirmed owner revocation from the detail drawer without replacing full account data with list data. |
| Billing | Keep both 253 migrations by full filename. Add nullable group 8K pricing and invalidate pre-8K authentication snapshots with version 32. Apply the upstream image-token multiplier rules and fallback rates to new usage. |
| Deployment | Retain fixed image digests, the managed update guard and existing deployment settings. API-key video relay requires explicit account opt-in. |

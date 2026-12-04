# Official v0.2.27 integration

The [risk report](upstream-risk.json) records the comparison inputs.
The [sync issue](https://github.com/HTExplicit/sub2api/issues/316) lists the
initial text conflicts.

| Surface | Integration decision |
| --- | --- |
| Gateway and billing | Adopt official Retry-After, single pre-output reset retry, client error sanitization, and Gemini 4 Argon/Carbon pricing. Keep the downstream prompt and observation hooks. |
| Moderation | Preserve deterministic cache expiry in the test and use the upstream cleanup to wait for background refreshes. Optional account exclusions follow their upstream default. |
| Console | Use the upstream scheduling threshold control and usage request ownership. Keep account jobs, model sync, the shared shell and responsive usage columns. |
| Build | Keep gobwas/ws v1.5.0 and the upstream x/image upgrade. Merge the Antigravity passthrough variables into the development Compose template. |

The official release adds no SQL migration.

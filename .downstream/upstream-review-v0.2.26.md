# Official v0.2.26 integration

The [risk report](upstream-risk.json) records the exact comparison inputs.
The [sync issue](https://github.com/HTExplicit/sub2api/issues/314) lists the
initial text conflicts.

| Surface | Integration decision |
| --- | --- |
| Gateway | Use the official Chat/Responses/Anthropic conversions, stream accounting and transport cooldowns. The Chat prompt runs at the existing final hook after Gemini signature normalization. Observation continues to skip production scheduling and activity writes. |
| Account administration | Use the official request-header variables, group preview and sync, and image input model declarations. Keep the existing model picker, account jobs and saved-credential visibility. With an unchanged connection, group preview uses the saved account ID even when the editor displays the revealed key. |
| Account statistics and console | Keep the account windows, existing refresh ownership and theme. Use the official help-tooltip placement, error trends and actual response model display. The new settings use upstream defaults. |

The official release adds no migration. The existing migration files and
checksums are unchanged.

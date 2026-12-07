# Official v0.2.28 integration

The [risk report](upstream-risk.json) records the comparison inputs.

| Surface | Integration decision |
| --- | --- |
| Gateway | Use the official Composite pool, protocol bridges, pricing checks and WebSocket continuation rules. Keep the downstream prompt and observation hooks in the existing forwarding and replay paths. |
| Accounts and console | Use the official Ollama Cloud platform and support legacy hosted account data. Keep the existing admin account jobs, usage row ownership, display density and mobile action layout. |
| Dependencies | Adopt the upstream DOMPurify and Vue I18n updates. Keep the downstream SheetJS and renderer WebSocket versions. |
| Data | Apply the official channel monitor provider CHECK migration by its full filename. Existing migration files and checksums are unchanged. |

The optional compression and Simple mode isolation settings follow the
deployed configuration and official defaults.

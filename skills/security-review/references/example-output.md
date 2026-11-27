| severity | file path | line | finding | fix |
|---|---|---:|---|---|
| High | accounts.py | 2 | The caller controls accountId and no ownership or role check is visible before modifying the account. | Derive the account from the authenticated principal or authorize membership before mutation. |
| Medium | accounts.py | 9 | Password-reset issuance has no visible per-account or per-address throttle. | Add bounded rate limits, abuse telemetry and uniform responses. |
| Medium | settings.py | 14 | Debug mode is enabled in the supplied configuration. | Set debug mode from a validated environment setting and disable it in production. |

**Scanner result:** exit code 0; no secret-pattern matches in the supplied source.

**Scope limitations:** Deployment policy, router authentication middleware and token lifetime settings were not supplied.

# API design scoring checklist

Start at 100 points. Deduct the listed weight only when the supplied contract fails the check. If a check cannot be assessed, mark it not assessable and do not deduct. Do not deduct twice for one underlying defect.

| id | area | check | points lost |
|---|---|---|---:|
| API-01 | Naming | Use resource-oriented nouns for collection paths. | 4 |
| API-02 | Naming | Use consistent pluralization and nesting depth. | 3 |
| API-03 | Naming | Use stable query parameter names. | 2 |
| API-04 | Status codes | Return 201 for newly created resources when appropriate. | 4 |
| API-05 | Status codes | Distinguish validation, authentication, authorization and conflict failures. | 4 |
| API-06 | Status codes | Define not-found behavior consistently. | 3 |
| API-07 | Pagination | Bound collection responses with a documented pagination model. | 4 |
| API-08 | Pagination | Define stable ordering for paginated results. | 3 |
| API-09 | Pagination | Document cursors and their invalidation behavior. | 2 |
| API-10 | Idempotency | Define replay behavior for retryable writes. | 4 |
| API-11 | Idempotency | Prevent duplicate side effects for the same idempotency key. | 4 |
| API-12 | Idempotency | Define key scope, expiry and payload mismatch behavior. | 3 |
| API-13 | Versioning | Define a clear compatibility and versioning policy. | 4 |
| API-14 | Versioning | Keep additive and breaking changes distinguishable. | 3 |
| API-15 | Versioning | Document deprecation and sunset behavior. | 2 |
| API-16 | Error shape | Use a stable machine-readable error schema. | 4 |
| API-17 | Error shape | Include field-level validation detail where relevant. | 3 |
| API-18 | Error shape | Include a request identifier without leaking internals. | 3 |
| API-19 | Authentication | Define the authentication scheme for protected operations. | 4 |
| API-20 | Authentication | Define scopes, roles or ownership requirements. | 4 |
| API-21 | Authentication | Avoid exposing credentials or sensitive fields in examples. | 3 |
| API-22 | Rate limiting | Document the rate-limit scope. | 4 |
| API-23 | Rate limiting | Define 429 behavior and retry guidance. | 3 |
| API-24 | Rate limiting | Document rate-limit headers. | 3 |
| API-25 | Validation | Constrain required fields, ranges, lengths and formats. | 4 |
| API-26 | Validation | Define nullable, omitted and default field behavior. | 3 |
| API-27 | Validation | Reject unsupported enum values and state transitions. | 3 |
| API-28 | Data safety | Define concurrency or optimistic-lock behavior. | 4 |
| API-29 | Data safety | Define request size and upload constraints. | 3 |
| API-30 | Documentation | Provide representative success and failure examples. | 3 |

The weights sum to 100. Calculate `score = 100 - total points lost`. Keep evidence for every deduction.

# OWASP-aligned review checklist

## Identity and access

- Verify every protected route enforces authentication server-side.
- Verify authorization is checked for the requested resource, not only the endpoint.
- Reject user-controlled tenant, owner and account identifiers without membership checks.
- Use established password hashing with current work factors.
- Require MFA for privileged operations where supported.
- Rate-limit login, recovery and verification flows.

## Input and output

- Parameterize SQL and query-builder expressions.
- Encode untrusted output for its rendering context.
- Validate file type, size, path and content independently.
- Prevent server-side request forgery with destination allowlists.
- Bound request sizes, parsing depth and decompression ratios.
- Reject unexpected fields in security-sensitive commands.

## Data protection

- Store secrets outside source code and image layers.
- Use TLS for sensitive network traffic.
- Use authenticated encryption for sensitive stored data.
- Avoid logging credentials, tokens and personal data.
- Apply explicit retention and deletion behavior.
- Rotate and revoke exposed credentials.

## Application configuration

- Disable debug and verbose error pages in production.
- Set secure cookie flags and narrow cookie scope.
- Configure an explicit CORS allowlist.
- Set a restrictive Content Security Policy where applicable.
- Avoid permissive object deserialization.
- Keep framework and runtime versions supported.

## Operations and integrity

- Verify webhook signatures and freshness windows.
- Make payment and privilege-changing operations idempotent.
- Enforce CSRF defenses for cookie-authenticated mutations.
- Use least-privilege service and database identities.
- Restrict outbound network access for sensitive workloads.
- Alert on repeated authentication failures and privilege changes.

## Evidence quality

- Cite exact source locations for confirmed findings.
- Distinguish source evidence from deployment assumptions.
- Record reachable attacker roles and required preconditions.
- Confirm fixes with regression tests.

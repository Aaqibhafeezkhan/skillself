---
name: security-review
description: The skill performs an OWASP-aligned review of source and configuration for injection, identity, access control, secrets, cryptography and unsafe defaults; use it when asking for a security audit or secret scan before release.
---

## Purpose

Review source code and deployment configuration for exploitable security weaknesses using the supplied OWASP-aligned checks.


## When to use

Use this skill when asked to perform a security review, OWASP audit, secret scan, authentication review, authorization check, or pre-release security assessment.


## Inputs needed

- The source files, configuration, or repository directory to inspect.
- The application trust boundary and deployment context when those details change exploitability.


## Step-by-step procedure

1. Read the relevant source and configuration without executing the application.
2. Identify entry points, trust boundaries, sensitive data, principals, and privileged operations.
3. Apply the checks in `references/owasp-checklist.md` to injection, authentication, authorization, cryptography, input handling, configuration, logging, dependencies and business-flow abuse.
4. Trace each high-risk value from source to sink and record the exact file and line.
5. Run `python3 skills/security-review/scripts/scan_secrets.py .` when a directory is supplied and capture its output without copying any matched secret.
6. Separate confirmed vulnerabilities from concerns requiring deployment evidence.
7. Rank findings by practical exploitability and impact, then give one concrete remediation per finding.


## Exact output format

Use a Markdown table with columns `severity`, `file path`, `line`, `finding`, and `fix`, sorted Critical, High, Medium, Low, Informational. After the table, add `Scanner result` with the exact scanner exit code and a `Scope limitations` sentence. Do not print secret values.


## Edge cases

- A secret-like test fixture is still reportable when committed to a real repository; label it as a fixture only when its non-production status is established.
- A scanner match is a lead, not proof that the credential is active.
- Missing deployment context must be recorded as an uncertainty, not guessed.
- Suppressed or generated files must not be silently treated as audited.


## Do not

- Do not reproduce credentials or private key material.
- Do not label a theoretical concern as a confirmed exploit.
- Do not claim complete coverage when source files or deployment settings were not supplied.


## Worked example summary

A controller trusts a client-supplied account identifier, a password-reset endpoint lacks throttling, and a repository contains a token-shaped assignment. The review explains the authorization failure and rate-limit gap while the scanner reports only a masked secret prefix.

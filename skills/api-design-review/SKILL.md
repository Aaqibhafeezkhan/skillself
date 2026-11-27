---
name: api-design-review
description: Reviews REST APIs and OpenAPI specs for naming, status codes, pagination, idempotency, versioning, error shape, authentication and rate limiting. Use it when someone says “review this API”, “audit this OpenAPI spec”, or “score this endpoint design”.
---

## Purpose

Score an API contract consistently and identify design decisions that create client ambiguity, data loss, security exposure or operational risk.


## When to use

Use this skill when the user supplies OpenAPI YAML/JSON, endpoint definitions, HTTP examples or a REST API description and requests a design review.


## Inputs needed

Require an OpenAPI document or enough endpoint definitions to assess the checklist. Ask for the missing contract when none is supplied. Ask for the authentication model only when it is not represented and affects scoring.


## Step-by-step procedure

1. Read the complete contract, including schemas, parameters, responses, security schemes and shared components. Record covered operations.
2. Read `references/checklist.md` and score each of its 30 checks as met, partly met or not met. Record points lost and evidence.
3. Inspect naming, HTTP semantics, pagination, retry safety, versioning, validation, error consistency, authentication and rate limiting.
4. Verify that deductions do not exceed 100 and calculate the score as 100 minus points lost. Record the arithmetic.
5. Order findings by points lost, then operation path and method. Return evidence and concrete contract changes.


## Exact output format

Start with `API design score: NN/100`. Then output a Markdown table with columns `points lost`, `check`, `operation`, `evidence`, `recommended change`. Sort by points lost descending. Omit checks that pass. Finish with `Scoring: 100 - total points lost = NN/100`.


## Edge cases

Do not award credit for controls merely mentioned in prose when the contract does not define them. Mark infrastructure-managed controls not assessable unless the contract or configuration proves them. Do not deduct twice for one root cause.


## Do not

- Do not infer behavior or context that the supplied source does not establish.
- Do not omit a required field, test or referenced checklist.
- Do not claim a review or validation passed without observing the result.

## Worked example summary

For a payment creation operation without idempotency, deduct the corresponding checklist points and recommend a documented key, scope and replay response.

---
name: test-plan-writer
description: The skill turns a feature brief or source file into a structured test plan; use it when asking for acceptance tests, unit/integration/e2e coverage, boundary cases, negative cases or a review of missing scenarios.
---

## Purpose

Convert feature requirements or source code into a structured, traceable test plan with meaningful boundary and negative coverage.


## When to use

Use this skill when asked to create a test plan, enumerate acceptance tests, design unit/integration/e2e coverage, or identify missing test scenarios for a feature.


## Inputs needed

- Feature description, acceptance criteria or source file.
- Known system boundaries and test tools when integration or end-to-end setup matters.


## Step-by-step procedure

1. Read the complete feature description or supplied source and extract observable behavior.
2. Identify inputs, outputs, state transitions, dependencies, permissions and side effects.
3. Read `references/test-design-techniques.md` and apply equivalence partitions, boundary values, state transitions and error guessing.
4. Assign each scenario to unit, integration or e2e based on the boundary it must exercise.
5. Include positive behavior, validation failures, authorization, dependency failures, concurrency and recovery where applicable.
6. Make each expected result observable and specific enough for an assertion.
7. Assign stable IDs and priorities based on user impact and failure likelihood.
8. Check that every acceptance criterion maps to at least one scenario and return the plan in the required shape.


## Exact output format

First return a Markdown table with columns `id`, `scenario`, `type (unit, integration, e2e)`, `input`, `expected result`, `priority`. Follow it with headings `Boundary cases` and `Negative cases`, each containing concise scenario bullets.


## Edge cases

- If no business rule is supplied for a field boundary, mark the expected boundary as unknown and ask for the rule.
- Do not turn implementation details into requirements unless the source itself defines them.
- A scenario may be split across test types when it crosses different system boundaries.


## Do not

- Do not write vague expected results such as “works correctly”.
- Do not classify an end-to-end scenario as a unit test.
- Do not invent acceptance criteria or business thresholds.


## Worked example summary

An order API validates customer ownership, line-item quantity and idempotency. The plan covers valid creation, zero quantity, duplicate keys, changed-body retries, unavailable products and authorization at service and HTTP boundaries.

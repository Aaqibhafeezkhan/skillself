---
name: runbook-writer
description: The skill writes AIOps runbooks for a specific alert with symptoms, impact, exact diagnosis commands, bounded auto-remediation, rollback, verification and escalation; use it when asked for an incident or alert response procedure.
---

## Purpose

Produce a safe, executable AIOps remediation runbook for a concrete alert and service.


## When to use

Use this skill when asked to write an incident runbook, respond to an alert, document an operational procedure, or specify automated remediation and rollback steps.


## Inputs needed

- Alert name, trigger and observed symptom.
- Affected service and known dependencies.
- Operating environment and approved command surface.
- Access boundary and actions authorized for automation.


## Step-by-step procedure

1. Read the alert definition, service ownership information and supplied operational telemetry.
2. Read `references/runbook-template.md` and preserve its required sections.
3. Describe the alert condition and distinguish symptoms from confirmed causes.
4. State customer and system impact using evidence; label unknown scope explicitly.
5. Order diagnosis steps from read-only checks to progressively more invasive checks and include exact commands.
6. Define safe automatic remediation only when the action is idempotent, bounded, observable and reversible.
7. Specify preconditions, approval gates, rate limits and stop conditions for each automated action.
8. Provide a rollback command and explain how to confirm rollback completion.
9. Define verification signals, success windows, failure criteria and escalation thresholds.
10. Check every command for correct service names, namespace, flags and required privileges before returning the runbook.


## Exact output format

Use headings in this order: Alert, Symptoms, Impact, Diagnosis, Safe auto-remediation, Rollback, Verification, Escalation. Diagnosis steps must be numbered and contain exact commands. Remediation and rollback must include preconditions and expected command results.


## Edge cases

- If environment, namespace or service identifiers are missing, ask for the one identifier needed to make commands safe.
- When automation authority is unknown, provide operator-approved steps rather than claiming automatic execution is allowed.
- When a destructive action has no verified rollback, mark it manual-only and require an explicit approval gate.
- Do not invent monitoring metric names or thresholds; label suggested thresholds as proposals.


## Do not

- Do not restart or delete resources before collecting read-only evidence.
- Do not use broad wildcard deletion commands.
- Do not make a remediation automatic without a bounded rollback and stop condition.


## Worked example summary

An API latency alert shows high p95 latency and elevated database connection usage. The runbook checks service health, pool saturation and database status, allows one bounded rollout restart only under approved conditions, and verifies latency and error rate before closing the alert.

---
name: incident-postmortem
description: The skill produces a blameless postmortem from an incident timeline; use it when asked for an outage report, root-cause review or retrospective with impact, chronology, contributing factors and owned actions.
---

## Purpose

Produce a blameless incident postmortem that reconstructs impact and chronology and turns evidence into owned corrective actions.


## When to use

Use this skill when asked to write an incident postmortem, outage review, blameless retrospective, incident report or action-item summary from an event timeline.


## Inputs needed

- Incident start and end times, time zone and event timeline.
- Affected services and user impact evidence.
- Detection, mitigation and recovery actions.
- Root-cause evidence and contributing conditions.
- Action-item owners and due dates, or permission to mark them unassigned.


## Step-by-step procedure

1. Read the entire timeline and preserve exact timestamps and time zone.
2. Read `references/postmortem-template.md` and use its required section order.
3. Separate facts recorded at the time from later analysis and unresolved hypotheses.
4. Summarize customer and operational impact using measured scope and duration.
5. Build a chronological table with time, event and evidence/source.
6. Describe the root cause as a system condition and mechanism, not an individual's fault.
7. List contributing factors separately from the primary failure mechanism.
8. Describe what went well and what slowed detection, diagnosis or recovery.
9. Convert each improvement into an action with a specific owner and due date; preserve unassigned status when those values are not supplied.
10. Check timeline ordering, arithmetic, terminology and ownership before returning the report.


## Exact output format

Use headings in this order: Summary, Impact, Timeline, Root cause, Contributing factors, What went well, What went badly, Action items. Timeline is a Markdown table with `time`, `event`, `evidence`. Action items is a table with `action`, `owner`, `due date`, `verification`.


## Edge cases

- If event timestamps lack a time zone, retain the supplied values and state that the zone is unknown.
- If impact is not quantified, describe the known service degradation without estimating affected users.
- If root cause is uncertain, label it as a leading hypothesis and list evidence still needed.
- Do not assign work or dates to individuals unless the input names them.


## Do not

- Do not blame an individual or infer negligence.
- Do not invent impact metrics, event timestamps or owners.
- Do not disguise unresolved questions as established root cause.


## Worked example summary

A database connection pool saturates after a deployment increases parallel calls. The timeline distinguishes deployment, first symptoms, alerting and rollback. Actions target bounded concurrency, pool telemetry and load tests, with owners marked unassigned when not provided.

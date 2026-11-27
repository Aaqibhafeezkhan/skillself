---
name: log-triage
description: The skill groups error logs by normalized stack trace, ranks repeated failures and identifies the first failing component; use it when asking to triage logs, compare exceptions or find a likely root cause.
---

## Purpose

Group repeated log failures by normalized stack trace, rank frequent patterns and identify the first failing component.


## When to use

Use this skill when asked to triage application logs, group similar exceptions, summarize an error dump, compare stack traces or identify a likely first failure.


## Inputs needed

- A log file path or complete log text.
- The service and runtime when known.
- The incident time window when the file contains unrelated events.


## Step-by-step procedure

1. Read the supplied log file and preserve original line numbers.
2. Normalize UUIDs, numeric identifiers, hexadecimal addresses and timestamps while preserving exception names and frame order.
3. Run `python3 skills/log-triage/scripts/group_traces.py application.log` and capture stdout and exit code.
4. Group stack traces using the script's normalized form; preserve the first source line for each group.
5. Inspect the highest-frequency traces and identify the first application-owned component in each causal chain.
6. Correlate timestamps and surrounding messages without merging distinct failures merely because they share a generic framework frame.
7. Rank probable root causes using frequency, temporal onset, component ownership and causal evidence.
8. Return the normalized groups and identify uncertainty where logs do not prove the cause.


## Exact output format

Start with `First failing component: component name or unknown`. Then provide a table with columns `rank`, `count`, `first line`, `normalized trace`, `probable cause`. Sort by descending count, then ascending first line. Finish with `Evidence limits` in one sentence.


## Edge cases

- If no stack trace exists, report that no groups were detected.
- If a trace is cut off, mark it truncated and do not invent frames.
- Normalize UUIDs, numeric identifiers, hexadecimal addresses and timestamps while preserving exception names and frame order.
- Keep different exception types separate even if their framework frames match.


## Do not

- Do not print tokens or secret-bearing log values.
- Do not treat the most frequent exception as proven root cause.
- Do not merge traces solely because they share the last framework frame.


## Worked example summary

Repeated `OrderNotFound` and `ConnectionTimeout` traces are grouped despite different order IDs and timestamps. The timeout appears first in the sequence and originates in the inventory client, which becomes the leading root-cause candidate.

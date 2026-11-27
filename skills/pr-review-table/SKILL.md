---
name: pr-review-table
description: Reviews a diff or pasted pull request and returns a strict line-by-line findings table. Use it when someone says “review this PR”, “check this diff”, “find bugs in this patch”, or asks for an approval verdict.
---

## Purpose

Review the supplied diff for correctness, regressions, security and test gaps. Quote each finding from the input instead of paraphrasing the offending line.


## When to use

Use this skill for a unified diff, pull-request patch or changed code when the requested result is a focused review.


## Inputs needed

Require the diff or changed code. Ask for the missing diff when none is supplied. Ask for repository context only when a finding depends on behavior outside the supplied change.


## Step-by-step procedure

1. Read the entire diff and identify file boundaries, changed lines and hunk context. Record the changed lines in source order.
2. Trace each changed path through the surrounding hunk and identify observable behavior, failure paths and compatibility risks. Record each candidate with its exact source line.
3. Apply the severity rules in `references/severity-guide.md`. Remove style-only comments that do not identify a concrete risk.
4. Order findings by severity, then file and line. Verify every quote is identical to the supplied input.
5. Choose one overall verdict based on whether a material issue blocks safe merge. Produce the verdict and strict table.


## Exact output format

Write exactly one first line: `Verdict: APPROVE` or `Verdict: REQUEST CHANGES`. Follow it with one Markdown table whose header is exactly `| serial no | exact line | fix |`. Include no prose outside that line and table. Number rows from 1 and quote the offending line verbatim. If no finding exists, return the header and separator with no data rows.


## Edge cases

Do not invent line numbers for omitted context. If no exact offending line is visible, do not fabricate a quote. Treat missing tests as a finding only when the changed behavior requires regression coverage.


## Do not

- Do not infer behavior or context that the supplied source does not establish.
- Do not omit a required field, test or referenced checklist.
- Do not claim a review or validation passed without observing the result.

## Worked example summary

For a changed nullable customer lookup that now dereferences the result, quote the dereference line exactly and request a null check that preserves the existing not-found contract.

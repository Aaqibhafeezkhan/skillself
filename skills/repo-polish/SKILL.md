---
name: repo-polish
description: The skill audits a GitHub repository for recruiter appeal and engineering hygiene; use it when asking to polish a portfolio project, review repository presentation, or improve its README, structure, metadata, history, tests and CI.
---

## Purpose

Assess whether a repository presents a credible, maintainable engineering project to a technical recruiter or hiring panel.


## When to use

Use this skill when asked to polish a GitHub repository, improve recruiter appeal, prepare a portfolio project, or audit repository presentation and engineering hygiene.


## Inputs needed

- The repository URL or checkout.
- The intended role or audience when the relevance of the project is role-specific.


## Step-by-step procedure

1. Inspect the README and verify its setup commands against actual files.
2. Inspect the folder layout, entry points, naming consistency and generated artifacts.
3. Verify the license file and repository metadata such as description and topics when available.
4. Inspect commit history for accidental secrets, noisy generated files, unclear messages and unreviewable batches.
5. Inspect test files, test commands and CI workflows for meaningful validation coverage.
6. Check pinned dependencies, runtime versions and external actions for reproducibility.
7. Use `references/recruiter-checklist.md` to assess all required areas.
8. Record only findings supported by inspected evidence and give a small, concrete fix for each.


## Exact output format

Return a Markdown table with columns `priority`, `area`, `finding`, and `fix`. Include rows for README quality, folder structure, naming consistency, license, repository description and topics, commit history hygiene, test presence, CI presence and pinned work. Sort P0, P1, P2, P3.


## Edge cases

- For an empty repository, mark implementation and test coverage as absent rather than judging unprovided code.
- If repository metadata is not accessible, state that it was not inspected.
- Do not assume a private CI status or branch protection setting from a README badge.


## Do not

- Do not invent project metrics or usage statistics.
- Do not recommend badges as a substitute for tests or documentation.
- Do not rewrite working architecture only to make the folder tree look fashionable.


## Worked example summary

A small TypeScript CLI has a clear entry point and tests but no license, no CI and README commands that reference an absent build script. The table prioritizes fixing inaccurate commands and adding a license and repeatable CI before optional metadata polish.

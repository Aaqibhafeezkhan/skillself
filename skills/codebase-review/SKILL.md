---
name: codebase-review
description: Detects Python/Django, JavaScript/React or Java/Spring Boot in supplied files and applies the matching checklist. Use it when someone says “audit this codebase”, “review my Django app”, “check this React project”, or “review this Spring Boot service”.
---

## Purpose

Detect the application stack and identify concrete security, performance, structure, testing and error-handling risks.


## When to use

Use this skill when the user supplies source files, a file tree, a module or several related files and requests an engineering review.


## Inputs needed

Require source files or a file tree with relevant code. Ask for missing source when none is supplied. Ask for the framework version only when a finding depends on version-specific behavior.


## Step-by-step procedure

1. Inventory supplied paths and read source, manifests, configuration and tests. Record evidence by path and line.
2. Detect Python/Django, JavaScript/React or Java/Spring Boot from manifests, imports and framework configuration. Record the detected stack.
3. Select `references/django.md`, `references/react.md` or `references/spring-boot.md`. Apply relevant checks and mark unavailable checks not assessable rather than passed.
4. Trace data flow, trust boundaries, resource ownership, asynchronous work, validation and error propagation. Record only issues supported by supplied code.
5. Sort findings by severity, path and line. Return the required five-column table.


## Exact output format

Return one Markdown table with exactly these columns in order: `severity`, `file path`, `line`, `issue`, `fix`. Sort Critical, High, Medium, Low, then path and line. Use `Not available` only when a line cannot be established. Add no verdict paragraph.


## Edge cases

Do not infer production configuration from sample environment files. Do not claim a control is absent when its file was not supplied. For ambiguous or mixed stacks, report only identifiable files and ask for the one missing file needed to disambiguate.


## Do not

- Do not infer behavior or context that the supplied source does not establish.
- Do not omit a required field, test or referenced checklist.
- Do not claim a review or validation passed without observing the result.

## Worked example summary

For a Django view with an unrestricted queryset, report the exact line and require a tenant-scoped queryset plus cross-tenant tests.

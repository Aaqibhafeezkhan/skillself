---
name: dockerfile-audit
description: The skill audits Dockerfiles for base-image pinning, non-root execution, package-layer hygiene, copy order, ADD misuse, health checks and secret-bearing build arguments; use it to harden a container image before release.
---

## Purpose

Find concrete Dockerfile risks and report each finding with a deterministic rule identifier.


## When to use

Use this skill when asked to audit, lint, harden, or review a Dockerfile or container build file for security and reproducibility.


## Inputs needed

- The complete Dockerfile content or a readable file path.
- The intended runtime user only when a specific non-root account name is required.


## Step-by-step procedure

1. Read the complete Dockerfile and preserve its original line numbering.
2. Identify every `FROM` instruction and flag an omitted tag, `latest`, or a mutable unpinned tag.
3. Check for a non-root `USER` instruction and flag its absence.
4. Inspect each `apt-get install` layer for `--no-install-recommends` and removal of `/var/lib/apt/lists/*` in that same layer.
5. Compare broad `COPY .` or `COPY ./` instructions with dependency-manifest copies and flag context copies that occur first.
6. Flag `ADD` when it is used for local files rather than archive extraction or a remote source with a documented reason.
7. Flag a missing `HEALTHCHECK` and secret-like values supplied through `ENV` or `ARG`.
8. Run `python3 skills/dockerfile-audit/scripts/lint_dockerfile.py Dockerfile` and capture its exact stdout and exit code.


## Exact output format

Return one row per finding as `line:rule:message`, sorted by ascending line number and then rule identifier. Do not add prose. A clean file produces `No findings.` and exit code zero.


## Edge cases

- A multi-stage Dockerfile needs a non-root runtime user in the final stage; a build-stage user does not satisfy the check.
- A pinned digest is accepted even if the tag is descriptive.
- Shell-form `RUN` commands are examined only for the specified package-manager rules.
- A `HEALTHCHECK NONE` is still an explicit health-check disablement and must be reported for a service image.


## Do not

- Do not infer that a base tag is immutable.
- Do not expose secret values in findings.
- Do not treat a build-stage `USER` as proof that the final image is non-root.


## Worked example summary

A multi-stage Node image copies the build context before `package.json`, uses an unpinned base tag, installs apt packages without cleanup, and omits a runtime user and health check. The linter emits one deterministic finding for each applicable rule.

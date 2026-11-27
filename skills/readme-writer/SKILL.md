---
name: readme-writer
description: The skill writes a human-sounding README from real repository evidence; use it when asked to create project documentation, explain setup or usage, or refresh a README after inspecting manifests, entry points, scripts and tests.
---

## Purpose

Write a usable README that describes only behavior proven by repository files.


## When to use

Use this skill when asked to write, replace, or improve a repository README, project overview, setup guide, or usage documentation.


## Inputs needed

- A repository checkout or complete relevant file listing and contents.
- The intended reader when it is not clear from the project itself.


## Step-by-step procedure

1. Inspect all package manifests, lockfiles, entry points, command scripts, tests, configuration examples and license files before drafting.
2. Run or inspect each referenced command and verify that the script or executable exists.
3. Trace documented features to implementation and tests; omit claims without supporting evidence.
4. Determine prerequisites and the supported runtime from manifests, CI and version files.
5. Write sections in this order: What it is, Why it exists, Quick start, Usage, Project structure, Configuration, Contributing, License.
6. Include exact installation and run commands supported by the repository.
7. Explain configuration keys only when their names and behavior appear in the code or sample configuration.
8. Compare every README command and feature claim with the inspected files and produce the complete Markdown document.


## Exact output format

Return the complete README Markdown with these eight headings in the required order. Do not add a preamble, change log, badge row, or unsupported feature list.


## Edge cases

- If the repository is empty, ask for the implementation or create only a truthful project-intent README when the user explicitly requests that scope.
- If a command requires a secret, document the variable name and safe setup without inventing a value.
- If no tests or configuration files exist, state that those elements are absent rather than fabricating commands.


## Do not

- Do not document commands that do not exist.
- Do not infer product features from the repository name.
- Do not claim platform support without build or CI evidence.


## Worked example summary

A small FastAPI service contains `pyproject.toml`, `src/catalog/main.py`, a `serve` script, environment parsing and pytest tests. The output describes the actual run command, documented environment keys and tested routes, with no claim of a database or deployment integration.

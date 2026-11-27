---
name: commit-and-dco
description: The skill groups changes into a requested maximum number of conventional commits and verifies author-matching DCO trailers; use it when preparing commits, squashing work, auditing sign-offs or checking a Git revision range.
---

## Purpose

Turn a change set into a small, reviewable sequence of conventional commits with author-matching DCO sign-offs.


## When to use

Use this skill when asked to split changes into commits, prepare commit messages, squash work, audit DCO sign-offs, or verify a commit range before pushing.


## Inputs needed

- The requested maximum number of commits.
- The changed files or Git revision range.
- The configured commit author name and email.


## Step-by-step procedure

1. Read `git status --short` and `git diff --stat` to establish the complete change set.
2. Read the configured author using `git config user.name` and `git config user.email`; ask for the identity if either value is missing.
3. Group files by one coherent purpose without separating a required implementation from its tests.
4. Write each message with a conventional type and scope, an imperative subject under 72 characters, and a body explaining why the change is needed.
5. Add exactly one `Signed-off-by: Name <email>` trailer matching that commit's author.
6. Create no more than the requested maximum and inspect every commit message and file list.
7. Run `python3 skills/commit-and-dco/scripts/check_signoff.py HEAD~1..HEAD` and record the command output and exit code.
8. Run relevant validation and tests before reporting the final revision range.


## Exact output format

Return a Markdown table with columns `commit`, `files`, `subject`, and `sign-off`. Follow it with `Validation` containing the exact command and exit code. Order commits oldest first.


## Edge cases

- A merge commit has multiple parents but still needs a matching sign-off if it is in the audited range.
- A missing author email is a blocking input; do not infer it from a GitHub username.
- A commit authored by another person must not receive a sign-off on their behalf.
- A clean working tree produces an explicit no-changes result rather than an empty commit.


## Do not

- Do not sign off for another contributor.
- Do not change the requested commit limit.
- Do not rewrite history before recording the existing head and final tree.


## Worked example summary

A change set touching a parser, its tests and documentation is split into a parser implementation commit and a separate docs commit. Both use imperative conventional subjects and a trailer matching the local author; the checker confirms the range.

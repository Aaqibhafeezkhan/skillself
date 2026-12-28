# Contributing

## Skill naming

Use lowercase letters, numbers and hyphens. Keep names under 65 characters and make the folder name identical to the name value in SKILL.md frontmatter.

## Required files

Every skill must include SKILL.md, agents/openai.yaml, references/trigger-tests.md, references/example-input.md and references/example-output.md. Add every skill-specific reference or script named by the skill. Keep procedures observable and output formats exact.

## Validation and tests

Run python3 scripts/validate_skills.py and python3 -m unittest discover -s tests from the repository root. Run every skill-specific script against its documented input before submitting a change. Do not submit a failing validator or test run. Run python3 scripts/check_docs_links.py to verify local documentation links and anchors.

## Commit messages and DCO

Use type(scope): imperative subject with a subject shorter than 72 characters. Explain why the change is needed in the body. End every commit with a Signed-off-by trailer whose name and email exactly match the commit author.

The DCO pull-request check verifies every commit introduced by the PR, including merge commits. It uses the full commit history to compare the PR base and head. To run the same check locally after fetching the base branch:

```bash
python3 skills/commit-and-dco/scripts/check_signoff.py origin/main..HEAD
```

If a commit is missing a matching trailer, amend or rebase that commit with its own sign-off. Signing only the latest commit does not sign earlier commits in the pull request.

## Review expectations

Keep changes scoped, add realistic examples, preserve the exact output contract and test edge cases. Do not add runtime dependencies, code comments, icons, emoji, placeholders or unfinished work.

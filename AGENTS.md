# Project overview

Maintain Skillself as a curated set of complete agent skills for real software development work. Each skill uses the open Agent Skills folder format and must be useful in Codex and Claude Code.

# Repository layout

- `skills/`: the 16 maintained skills.
- `scripts/`: validator, installer and deterministic audit utilities.
- `tests/`: standard-library `unittest` coverage.
- `.github/workflows/deploy.yml`: the single manual GitHub Release workflow.

# Commands

- Validate all skills: `python3 scripts/validate_skills.py`
- Run the full test suite: `python3 -m unittest discover -s tests`
- Preview a Codex repository install: `python3 scripts/install_skills.py --target codex --scope repo --dry-run`
- Audit a Dockerfile: `python3 skills/dockerfile-audit/scripts/lint_dockerfile.py Dockerfile`
- Scan a directory for secrets: `python3 skills/security-review/scripts/scan_secrets.py .`
- Verify commit sign-offs: `python3 skills/commit-and-dco/scripts/check_signoff.py BASE..HEAD`
- Group log traces: `python3 skills/log-triage/scripts/group_traces.py application.log`

# Skill authoring rules

Give each skill exactly two frontmatter keys: `name` and `description`. Keep the body under 400 lines and order it as purpose, when to use, inputs needed, numbered procedure, exact output format, edge cases and worked example summary. Make every procedure step end with an observable result. Ask for one missing required input instead of guessing. Keep longer material in one-level-deep `references/` files and link to each file. Include five activation phrases, three near misses, realistic input and exact output.

# Hard rules

Use Python 3 standard library only. Keep every file complete and newline-terminated. Do not add code comments, icons, emoji, placeholders, unfinished-work markers, sample data named `foo`, `bar` or `example`, empty folders or unlisted files. Never claim an audit or test passed without running it.

# Reference file format

`references/trigger-tests.md` has an activation section headed `## Activation phrases` (the earlier `# Trigger tests` title with `## Should activate` is also accepted) containing at least five numbered or bulleted items, and a `## Near misses` section containing at least three items. Each item is a quoted phrase with its reason. `references/example-input.md` and `references/example-output.md` each contain at least one substantive line that is not a heading or code fence. The validator checks these sections, item counts and example content for every skill.

# Definition of done

The validator passes, the full test suite passes, every skill-specific script runs against its documented input, the README catalog links to all 16 folders, installer dry runs work for every target and scope, there are no code comments or emoji, and each commit has a matching sign-off.

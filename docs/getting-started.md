---
layout: default
title: Getting started
---

# Getting started

Skillself contains 16 self-contained Agent Skills. Each skill has a SKILL.md, agent metadata, activation tests, realistic example input and exact example output. Some skills also include focused references or deterministic Python utilities.

## Supported agents

- **OpenAI Codex:** repository scope installs into .agents/skills; user scope installs into the user-level .agents/skills directory.
- **Claude Code:** repository scope installs into .claude/skills; user scope installs into the user-level .claude/skills directory.

## Install

Run these commands from the Skillself repository root. Add --dry-run to preview the destination before copying files.

Codex repository scope:

```bash
python3 scripts/install_skills.py --target codex --scope repo
python3 scripts/install_skills.py --target codex --scope repo --dry-run
```

Codex user scope:

```bash
python3 scripts/install_skills.py --target codex --scope user
python3 scripts/install_skills.py --target codex --scope user --dry-run
```

Claude Code repository scope:

```bash
python3 scripts/install_skills.py --target claude --scope repo
python3 scripts/install_skills.py --target claude --scope repo --dry-run
```

Claude Code user scope:

```bash
python3 scripts/install_skills.py --target claude --scope user
python3 scripts/install_skills.py --target claude --scope user --dry-run
```

Select a subset with --skills pr-review-table,security-review. The installer refuses to replace an existing skill directory unless --force is supplied.

## Validate the repository

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
python3 scripts/check_docs_links.py
```

Run a skill-specific utility against the input described by its skill guide. The skill catalogue links to each skill's complete usage guidance, inputs, outputs, and limitations.

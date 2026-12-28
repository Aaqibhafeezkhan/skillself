---
layout: default
title: Creating a skill
---

# Creating a skill

A maintained skill lives in skills/<skill-name>/ and follows the repository's Agent Skills folder format.

## Required structure

```text
skills/<skill-name>/
  SKILL.md
  agents/
    openai.yaml
  references/
    trigger-tests.md
    example-input.md
    example-output.md
  scripts/
```

The scripts/ directory is included only when the skill needs a deterministic utility. Keep longer material in one-level-deep references/ files and link each reference from SKILL.md.

## Skill instructions

- Use lowercase letters, numbers and hyphens in the folder and skill name.
- Give SKILL.md exactly two frontmatter keys: name and description.
- Keep the main skill body under 400 lines.
- Order the body as purpose, when to use, inputs needed, numbered procedure, exact output format, edge cases, and worked example summary.
- Make every procedure step end with an observable result.
- Ask for one missing required input instead of guessing.
- Include at least five activation phrases and three near misses in references/trigger-tests.md.
- Give references/example-input.md and references/example-output.md substantive content, not headings alone.
- Avoid runtime dependencies beyond the Python 3 standard library for repository utilities.

## Validation

Run the repository validator and unit tests:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

Run each skill-specific utility against its documented input, then run the documentation link checker:

```bash
python3 scripts/check_docs_links.py
```

The validator checks the maintained skill folders, metadata, required references, activation tests, examples, catalog entries, links, and named files.

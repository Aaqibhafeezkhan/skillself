Skillself is a curated collection of 16 complete agent skills for real software development work. Each skill follows the open Agent Skills folder format and includes activation tests, realistic example input and exact example output, plus any specialist references or deterministic scripts needed for its workflow.

## Compatibility

OpenAI Codex: install skills into a repository or user .agents/skills directory.

Claude Code: install skills into a repository or user .claude/skills directory.

## Documentation

The browsable documentation source is maintained in [docs/](docs/index.md), including getting started, the complete skill catalogue, skill-authoring guidance, contribution and support information, and release policy. The site is ready for GitHub Pages from the main branch's /docs folder; a repository administrator must enable that source in Settings → Pages before the public site is available at [aaqibhafeezkhan.github.io/skillself](https://aaqibhafeezkhan.github.io/skillself/).

## Skill catalog

| name | category | description | folder |
|---|---|---|---|
| `pr-review-table` | Review | Reviews a diff and returns a verdict with exact-line findings. | [skills/pr-review-table](skills/pr-review-table/) |
| `codebase-review` | Review | Detects Django, React or Spring Boot and applies the matching checklist. | [skills/codebase-review](skills/codebase-review/) |
| `api-design-review` | Review | Scores REST and OpenAPI contracts across 30 design checks. | [skills/api-design-review](skills/api-design-review/) |
| `dockerfile-audit` | Review | Finds Dockerfile hardening and reproducibility problems. | [skills/dockerfile-audit](skills/dockerfile-audit/) |
| `security-review` | Review | Reviews application security and scans source files for leaked secrets. | [skills/security-review](skills/security-review/) |
| `readme-writer` | Writing | Writes repository documentation from inspected implementation evidence. | [skills/readme-writer](skills/readme-writer/) |
| `exhaustive-prompt-spec` | Writing | Converts an app idea into an implementation-ready build specification. | [skills/exhaustive-prompt-spec](skills/exhaustive-prompt-spec/) |
| `commit-and-dco` | Writing | Groups changes into conventional commits and verifies DCO sign-offs. | [skills/commit-and-dco](skills/commit-and-dco/) |
| `repo-polish` | Writing | Audits repository presentation and engineering hygiene for a portfolio. | [skills/repo-polish](skills/repo-polish/) |
| `spring-boot-endpoint` | Scaffolding | Generates a layered Spring Boot endpoint with supporting tests. | [skills/spring-boot-endpoint](skills/spring-boot-endpoint/) |
| `react-component-spec` | Scaffolding | Specifies typed, accessible React components and tests. | [skills/react-component-spec](skills/react-component-spec/) |
| `django-app-scaffold` | Scaffolding | Generates a Django REST app with permissions, tests and migration commands. | [skills/django-app-scaffold](skills/django-app-scaffold/) |
| `test-plan-writer` | Scaffolding | Builds traceable test scenarios with boundary and negative coverage. | [skills/test-plan-writer](skills/test-plan-writer/) |
| `runbook-writer` | Operations | Writes alert-specific diagnosis, remediation, rollback and verification runbooks. | [skills/runbook-writer](skills/runbook-writer/) |
| `log-triage` | Operations | Groups normalized traces and ranks recurring failures. | [skills/log-triage](skills/log-triage/) |
| `incident-postmortem` | Operations | Produces blameless, evidence-based incident postmortems. | [skills/incident-postmortem](skills/incident-postmortem/) |

## Install

Run the installer from the repository root. Add --dry-run to preview the destination and actions before copying files.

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

## Skill structure

```text
skills/<skill-name>/
  SKILL.md
  agents/openai.yaml
  references/
    trigger-tests.md
    example-input.md
    example-output.md
  scripts/
```

The three standard reference files define activation phrases, a realistic input and the required output. Skill-specific reference files document detailed checklists and conventions. Only skills that require a deterministic utility include scripts/.

## Validate and test

Run both checks from the repository root:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
python3 scripts/check_docs_links.py
```

The validator checks all 16 required folders, frontmatter, agent metadata, required references and their activation phrases, near misses and example content, links and named files. It also parses the Skill catalog table above and reports missing, duplicate, stale or malformed entries, links to non-existent folders and skill folders missing from the catalog, so the catalog must list every maintained skill exactly once with a link to its folder. The tests use Python's standard library and create fixtures in temporary directories.

Run the four skill-specific utilities directly:

```bash
python3 skills/dockerfile-audit/scripts/lint_dockerfile.py Dockerfile
python3 skills/security-review/scripts/scan_secrets.py .
python3 skills/commit-and-dco/scripts/check_signoff.py BASE..HEAD
python3 skills/log-triage/scripts/group_traces.py application.log
```

The Dockerfile linter, secret scanner and DCO checker return a non-zero status when they find a problem. The trace grouper returns normalized groups in frequency order.

GitHub Actions has one manual-only release workflow at `.github/workflows/deploy.yml`. It publishes a GitHub Release only after the stable version, citation metadata, matching changelog section, and unused tag/release have been verified. It does not run the test suite; complete the release checklist in [Versioning and releases](docs/releasing.md) before dispatching it. Verify DCO locally with `python3 skills/commit-and-dco/scripts/check_signoff.py origin/main..HEAD`.

## How to add a skill

1. Create skills/<skill-name>/SKILL.md with exactly name and description frontmatter keys.
2. Add agents/openai.yaml with the interface display name and short description.
3. Add the three required reference files: references/trigger-tests.md with ## Activation phrases (at least five items) and ## Near misses (at least three items), plus references/example-input.md and references/example-output.md with complete input/output content.
4. Add only the reference files and scripts required by the skill, and link to them from SKILL.md.
5. Add the skill to the Skill catalog table with a link to its folder.
6. Keep procedures numbered, ask for missing required inputs, state an exact output format and include three common mistakes to avoid.
7. Run the validator, full test suite and every skill-specific utility against its documented input.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before changing a skill or utility. Run the repository validator, unit tests, and the utilities affected by your change before opening a pull request. Every commit needs a matching DCO sign-off. Verify the full pull-request range locally with `python3 skills/commit-and-dco/scripts/check_signoff.py origin/main..HEAD` before opening a PR.

## Community

Use [GitHub Discussions](https://github.com/Aaqibhafeezkhan/skillself/discussions) for usage questions, ideas and examples. Keep bug reports and actionable feature requests in [GitHub Issues](https://github.com/Aaqibhafeezkhan/skillself/issues). Read the [Code of Conduct](CODE_OF_CONDUCT.md) before participating.

## Security

Report suspected vulnerabilities privately using the process in SECURITY.md. Do not publish exploitable details in a public issue.

## License

This repository is licensed under the MIT License. See LICENSE.

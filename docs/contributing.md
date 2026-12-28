---
layout: default
title: Contributing
---

# Contributing

Read [CONTRIBUTING.md](../CONTRIBUTING.md) before changing a skill or utility. The repository expects focused changes, realistic examples, complete documentation, and a passing validator and test suite.

## Commit sign-off

Every commit must include a Signed-off-by trailer matching the commit author's name and email. The pull-request DCO workflow checks every commit introduced by a PR, including merge commits. It fetches complete history so the base-to-head range is available.

To reproduce the check locally after fetching the base branch:

```bash
python3 skills/commit-and-dco/scripts/check_signoff.py origin/main..HEAD
```

To add the required trailer to the latest commit:

```bash
git commit --amend --signoff
```

For multiple unsigned commits, amend or rebase the affected commits so every commit in the submitted range has its own matching sign-off. Do not rely on signing only the final commit.

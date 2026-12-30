---
layout: default
title: Versioning and releases
---

# Versioning and releases

Skillself uses Semantic Versioning and a manually dispatched GitHub Release workflow. The workflow publishes the existing source repository as a versioned GitHub Release and relies on GitHub's generated source archives.

## Version source of truth

The root VERSION file is the canonical version source. Keep CITATION.cff's version value identical. The current development version is 0.1.0-dev; it is a pre-release identifier, not a published GitHub Release. The first stable release is expected to use a v0.1.0 tag after the release checklist passes.

## Version increments

Before version 1.0.0, use the 0.x line for development: increment the minor component for a new skill, a substantial capability, or a change to an existing skill's output contract; increment the patch component for compatible corrections, utility fixes, and documentation corrections. Breaking changes may occur before 1.0.0 and must be called out in the changelog.

From 1.0.0 onward, follow standard SemVer: major for incompatible skill, installer, or output-contract changes; minor for backward-compatible capabilities or skills; patch for compatible fixes.

## Changelog

Maintain CHANGELOG.md with an [Unreleased] section and the categories Added, Changed, Fixed, Removed, and Security when applicable. Before a release, move the shipped entries into a dated version heading and start a fresh [Unreleased] section. Keep entries user-facing and describe material behaviour changes.

## Release checklist

1. Review the exact commit range and confirm that the release contains only intended changes.
2. Run python3 scripts/validate_skills.py and python3 -m unittest discover -s tests.
3. Run every affected skill-specific utility and the installer dry run for Codex and Claude Code, at repository and user scope.
4. Run python3 scripts/check_docs_links.py.
5. Update CHANGELOG.md, then update VERSION and the matching CITATION.cff value.
6. Verify the repository license, citation metadata, documentation, and compatibility claims.
7. Confirm that VERSION and CITATION.cff contain the stable X.Y.Z value and CHANGELOG.md has a matching `## [X.Y.Z]` section.
8. Open **Actions → Publish Skillself release → Run workflow** on `main` and dispatch the release.
9. Verify the published `vX.Y.Z` GitHub Release and GitHub's citation interface.

The workflow rejects development/prerelease versions, mismatched VERSION and CITATION.cff values, a missing versioned changelog section, and a tag or release that already exists. Complete the validation checklist and review the release contents before manually dispatching it. The workflow does not run the validator, test suite, or skill-specific utilities.

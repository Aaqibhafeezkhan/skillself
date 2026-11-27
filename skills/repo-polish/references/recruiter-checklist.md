# Recruiter-facing repository checklist

## P0: trust and safety

- Check that no credentials, tokens or private keys are committed.
- Check that installation instructions do not run destructive commands silently.
- Check that the license is present and consistent with the project intent.

## P1: reproducibility

- Verify every README command against an actual script or documented tool.
- Verify the supported runtime from configuration and CI.
- Verify dependency manifests and lockfiles are consistent.
- Verify third-party CI actions use reviewed version references.
- Verify a clean checkout can execute the documented test command.
- Verify failures produce actionable output.

## P1: engineering evidence

- Confirm tests cover core behavior and important edge cases.
- Confirm CI runs the same essential checks contributors can run locally.
- Confirm modules have clear responsibilities and stable boundaries.
- Confirm naming is consistent across packages, files and public APIs.
- Confirm errors and configuration failures are handled deliberately.
- Confirm generated artifacts and local caches are excluded.

## P2: presentation

- Write a concise description that states what the repository does.
- Add a short README introduction and accurate quick start.
- Explain project structure and configuration.
- Link examples to maintained source files.
- Add only useful GitHub topics that describe actual technology or purpose.
- Use an appropriate license and mention it in the README.
- Remove stale badges, screenshots and links.
- Keep commit subjects understandable and focused.
- Avoid giant unrelated commits and unexplained binary files.
- Include contribution instructions proportionate to project size.

## P3: refinement

- Improve naming that causes ambiguity.
- Document non-obvious trade-offs.
- Add a small example that can be executed.
- Keep the repository description consistent with the README.
- Review the first screen of the README at desktop and mobile widths.

import argparse
import re
import sys
from pathlib import Path

DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "Pipfile", "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock", "pom.xml", "build.gradle", "go.mod", "Gemfile", "Cargo.toml")
SECRET_NAME = re.compile(r"(?i)(password|passwd|secret|token|api[_-]?key|access[_-]?key|private[_-]?key)")


def logical_instructions(text):
    pending = ""
    start = 0
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if not pending:
            start = number
        pending += " " + line.rstrip("\\").strip()
        if raw.rstrip().endswith("\\"):
            continue
        instruction, _, value = pending.strip().partition(" ")
        yield start, instruction.upper(), value.strip()
        pending = ""
    if pending:
        instruction, _, value = pending.strip().partition(" ")
        yield start, instruction.upper(), value.strip()


def lint_dockerfile_text(text):
    instructions = list(logical_instructions(text))
    findings = []
    stages = []
    for number, instruction, value in instructions:
        if instruction == "FROM":
            stages.append({"line": number, "instructions": []})
        if stages:
            stages[-1]["instructions"].append((number, instruction, value))
    if not stages:
        stages = [{"line": 1, "instructions": instructions}]
    for stage in stages:
        bases = [item for item in stage["instructions"] if item[1] == "FROM"]
        for number, _, value in bases:
            parts = value.split()
            image = next((part for part in parts if not part.startswith("--")), "")
            if image.lower() == "scratch":
                continue
            tag = image.rsplit("/", 1)[-1]
            if "@sha256:" not in image and (":" not in tag or tag.endswith(":latest")):
                findings.append((number, "unpinned-base", "Base image must use a version tag or sha256 digest"))
        for number, instruction, value in stage["instructions"]:
            if instruction == "ADD":
                parts = value.split()
                while parts and parts[0].startswith("--"):
                    option = parts.pop(0)
                    if "=" not in option and parts:
                        parts.pop(0)
                sources = parts[:-1] if len(parts) >= 2 else []
                if any(not source.startswith(("https://", "http://")) for source in sources):
                    findings.append((number, "add-local-file", "Use COPY for local files instead of ADD"))
            if instruction in {"ARG", "ENV"} and SECRET_NAME.search(value):
                findings.append((number, "secret-build-variable", "Do not set secret material through ARG or ENV"))
            if instruction == "RUN" and re.search(r"\bapt-get\s+install\b", value):
                if "--no-install-recommends" not in value:
                    findings.append((number, "apt-no-recommends", "apt-get install must use --no-install-recommends in this RUN layer"))
                if not re.search(r"rm\s+-rf\s+/var/lib/apt/lists/\*", value):
                    findings.append((number, "apt-list-cleanup", "Remove /var/lib/apt/lists/* in the same RUN layer"))
    final_stage = stages[-1]
    final_instructions = final_stage["instructions"]
    user_instructions = [item for item in final_instructions if item[1] == "USER"]
    final_user = user_instructions[-1][2].strip().lower().split() if user_instructions else []
    if not final_user or final_user[0] in {"root", "0", "0:0"}:
        user_line = user_instructions[-1][0] if user_instructions else final_stage["line"]
        findings.append((user_line, "missing-user", "Final image stage does not select a non-root runtime user"))
    healthchecks = [item for item in final_instructions if item[1] == "HEALTHCHECK"]
    if not healthchecks or healthchecks[-1][2].strip().upper().startswith("NONE"):
        health_line = healthchecks[-1][0] if healthchecks else final_stage["line"]
        findings.append((health_line, "missing-healthcheck", "Final image stage has no active HEALTHCHECK instruction"))
    copies = [item for item in instructions if item[1] == "COPY"]
    def copy_sources(value):
        parts = value.split()
        while parts and parts[0].startswith("--"):
            option = parts.pop(0)
            if "=" not in option and parts:
                parts.pop(0)
        return parts[:-1] if len(parts) >= 2 else []

    broad = [number for number, _, value in copies if any(part in {".", "./"} for part in copy_sources(value))]
    manifests = [number for number, _, value in copies if any(any(manifest in Path(source).name for manifest in DEPENDENCY_FILES) for source in copy_sources(value))]
    if broad and (not manifests or min(broad) < min(manifests)):
        number = min(broad)
        findings.append((number, "copy-context-before-manifest", "Copy dependency manifests before the full build context"))
    return sorted(set(findings), key=lambda item: (item[0], item[1]))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Audit a Dockerfile for common build and runtime risks")
    parser.add_argument("dockerfile", type=Path)
    args = parser.parse_args(argv)
    try:
        text = args.dockerfile.read_text(encoding="utf-8")
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    findings = lint_dockerfile_text(text)
    for number, rule, message in findings:
        print(f"{number}:{rule}:{message}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

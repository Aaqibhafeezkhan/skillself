import argparse
import re
import sys
from pathlib import Path

REQUIRED_SKILLS = {
    "pr-review-table",
    "codebase-review",
    "api-design-review",
    "dockerfile-audit",
    "security-review",
    "readme-writer",
    "exhaustive-prompt-spec",
    "commit-and-dco",
    "repo-polish",
    "spring-boot-endpoint",
    "react-component-spec",
    "django-app-scaffold",
    "test-plan-writer",
    "runbook-writer",
    "log-triage",
    "incident-postmortem",
}
NAME_PATTERN = re.compile(r"^[a-z0-9-]{1,64}$")
LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
PATH_PATTERN = re.compile(r"\b(?:scripts|references)/[A-Za-z0-9_./-]+")


def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None, "frontmatter must start on the first line"
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, "frontmatter closing delimiter is missing"
    values = {}
    for line in lines[1:end]:
        if ":" not in line:
            return None, "frontmatter entries must use key: value syntax"
        key, value = line.split(":", 1)
        key = key.strip()
        if not key or key in values:
            return None, "frontmatter contains an empty or duplicate key"
        values[key] = value.strip().strip("\"'")
    if set(values) != {"name", "description"}:
        return None, "frontmatter must contain exactly name and description"
    return values, None


def validate_skill_dir(skill_dir):
    errors = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return ["missing SKILL.md"]
    text = skill_file.read_text(encoding="utf-8")
    frontmatter, error = parse_frontmatter(text)
    if error:
        errors.append(error)
    else:
        if not NAME_PATTERN.fullmatch(frontmatter["name"]):
            errors.append("name must use lowercase letters, numbers and hyphens and be at most 64 characters")
        if frontmatter["name"] != skill_dir.name:
            errors.append("name does not match the skill folder")
        if not frontmatter["description"]:
            errors.append("description is empty")
        if len(frontmatter["description"]) > 1024:
            errors.append("description exceeds 1024 characters")
    if len(text.splitlines()) > 400:
        errors.append("SKILL.md exceeds 400 lines")
    agent_file = skill_dir / "agents" / "openai.yaml"
    if not agent_file.is_file():
        errors.append("missing agents/openai.yaml")
    else:
        agent_lines = [line.rstrip() for line in agent_file.read_text(encoding="utf-8").splitlines() if line.strip()]
        expected = ["interface:", "  display_name:", "  short_description:"]
        if len(agent_lines) != 3 or agent_lines[0] != expected[0] or not agent_lines[1].startswith(expected[1]) or not agent_lines[2].startswith(expected[2]):
            errors.append("agents/openai.yaml must contain only interface, display_name and short_description")
        else:
            display_name = agent_lines[1].split(":", 1)[1].strip().strip("\"'")
            short_description = agent_lines[2].split(":", 1)[1].strip().strip("\"'")
            if not display_name or len(display_name) >= 40:
                errors.append("display_name must be non-empty and under 40 characters")
            if not short_description or len(short_description) >= 100 or "." not in short_description:
                errors.append("short_description must be one sentence under 100 characters")
    required_refs = ["trigger-tests.md", "example-input.md", "example-output.md"]
    for filename in required_refs:
        if not (skill_dir / "references" / filename).is_file():
            errors.append("missing references/" + filename)
    markdown_files = list(skill_dir.rglob("*.md"))
    for markdown_file in markdown_files:
        body = markdown_file.read_text(encoding="utf-8")
        for target in LINK_PATTERN.findall(body):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (markdown_file.parent / target).resolve().exists():
                errors.append("broken relative link in " + str(markdown_file.relative_to(skill_dir)) + ": " + target)
        if markdown_file == skill_file:
            for target in PATH_PATTERN.findall(body):
                if not (skill_dir / target).is_file():
                    errors.append("referenced file does not exist: " + target)
    return errors


def validate_repository(root, skills_so_far=False):
    skills_root = root / "skills"
    if not skills_root.is_dir():
        if skills_so_far:
            return []
        return [("skills", ["missing skills directory"])]
    existing = sorted(path for path in skills_root.iterdir() if path.is_dir())
    required = {path.name for path in existing} if skills_so_far else REQUIRED_SKILLS
    missing = sorted(required - {path.name for path in existing})
    results = []
    if missing:
        results.append(("skills", ["missing required skill folders: " + ", ".join(missing)]))
    for skill_dir in existing:
        if skill_dir.name not in REQUIRED_SKILLS:
            results.append((skill_dir.name, ["unexpected skill folder is not in the catalogue"]))
        else:
            results.append((skill_dir.name, validate_skill_dir(skill_dir)))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate the Agent Skills collection")
    parser.add_argument("--skills-so-far", action="store_true")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    results = validate_repository(args.root.resolve(), args.skills_so_far)
    failed = False
    for name, errors in results:
        if errors:
            failed = True
            for error in errors:
                print("FAIL " + name + ": " + error)
        else:
            print("PASS " + name)
    if not results and args.skills_so_far:
        print("PASS skills-so-far (no skill folders added yet)")
    elif not results:
        print("FAIL skills: no skill folders found")
        failed = True
    print("FAIL repository validation" if failed else "PASS repository validation")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "codex": (".agents", "skills"),
    "claude": (".claude", "skills"),
}


def install_skills(skill_names, targets, scope, dest_root, home_root, dry_run, force, source_root=ROOT):
    errors = []
    available = {path.name for path in (source_root / "skills").iterdir() if path.is_dir()}
    for name in skill_names:
        if name not in available:
            errors.append("unknown skill: " + name)
    for target in targets:
        if target not in TARGETS:
            errors.append("unknown target: " + target)
    if scope not in {"repo", "user"}:
        errors.append("unknown scope: " + scope)
    if errors:
        return [], errors
    actions = []
    destinations = []
    for target in targets:
        parent, child = TARGETS[target]
        base = dest_root if scope == "repo" else home_root
        destination_root = base / parent / child
        for name in skill_names:
            destinations.append((
                source_root / "skills" / name,
                destination_root / name,
                destination_root,
            ))

    if len(targets) > 1 and not force:
        conflicts = [(source, destination, root) for source, destination, root in destinations if destination.exists()]
        if conflicts:
            for _, destination, _ in conflicts:
                errors.append("refused existing skill: " + str(destination))
                actions.append("REFUSED " + str(destination))
            return actions, errors

    for source, destination, destination_root in destinations:
        if destination.exists() and not force:
            errors.append("refused existing skill: " + str(destination))
            actions.append("REFUSED " + str(destination))
            continue
        if dry_run:
            action = "WOULD-REPLACE " if destination.exists() else "WOULD-INSTALL "
            actions.append(action + str(destination))
            continue
        try:
            destination_root.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                shutil.rmtree(destination)
            shutil.copytree(source, destination)
            actions.append("INSTALLED " + str(destination))
        except OSError as exc:
            errors.append("install failed for " + str(destination) + ": " + str(exc))
            actions.append("FAILED " + str(destination))
    return actions, errors


def main(argv=None):
    parser = argparse.ArgumentParser(description="Install skills for Codex, Claude Code or both")
    parser.add_argument("--target", choices=("codex", "claude", "both"), default="both")
    parser.add_argument("--scope", choices=("repo", "user"), default="repo")
    parser.add_argument("--dest-root", type=Path, default=Path.cwd())
    parser.add_argument("--skills", default="all")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)
    names = sorted(path.name for path in (ROOT / "skills").iterdir() if path.is_dir()) if args.skills == "all" else [item.strip() for item in args.skills.split(",") if item.strip()]
    targets = ("codex", "claude") if args.target == "both" else (args.target,)
    actions, errors = install_skills(names, targets, args.scope, args.dest_root.resolve(), Path.home(), args.dry_run, args.force)
    for action in actions:
        print(action)
    for error in errors:
        print("ERROR " + error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

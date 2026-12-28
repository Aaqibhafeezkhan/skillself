import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"(?<!!)\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")


def slugify(value):
    value = value.replace(chr(96), "")
    value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"<[^>]+>", "", value)
    value = value.lower()
    value = re.sub(r"[^a-z0-9\s-]", "", value)
    return re.sub(r"\s+", "-", value.strip())


def markdown_files(root):
    paths = [root / "README.md", root / "CONTRIBUTING.md", root / "SUPPORT.md"]
    paths.extend(sorted((root / "docs").rglob("*.md")))
    return [path for path in paths if path.is_file()]


def heading_anchors(path):
    anchors = set()
    counts = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = HEADING.match(line)
        if not match:
            continue
        slug = slugify(match.group(1))
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    return anchors


def check_links(root, paths=None):
    root = Path(root).resolve()
    paths = paths if paths is not None else markdown_files(root)
    errors = []
    for source in paths:
        content = source.read_text(encoding="utf-8")
        for match in LINK.finditer(content):
            target_text = (match.group(1) or match.group(2) or "").strip()
            parsed = urlsplit(target_text)
            if parsed.scheme or parsed.netloc:
                continue
            decoded = unquote(parsed.path)
            target = (root / decoded.lstrip("/")) if decoded.startswith("/") else (source.parent / decoded if decoded else source)
            target = target.resolve()
            line = content.count("\n", 0, match.start()) + 1
            if not target.exists():
                errors.append(f"{source.relative_to(root)}:{line}: missing link target {parsed.path or '#'}")
                continue
            if target.is_dir():
                candidates = [target / "index.md", target / "README.md", target / "SKILL.md"]
                target = next((candidate for candidate in candidates if candidate.is_file()), None)
                if target is None:
                    errors.append(f"{source.relative_to(root)}:{line}: directory link has no index")
                    continue
            if parsed.fragment and target.suffix.lower() == ".md":
                anchors = heading_anchors(target)
                fragment = unquote(parsed.fragment).lower()
                if fragment not in anchors:
                    errors.append(f"{source.relative_to(root)}:{line}: missing anchor #{parsed.fragment} in {target.relative_to(root)}")
    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    errors = check_links(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("All checked local Markdown links and anchors resolve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

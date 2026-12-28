import argparse
import re
import subprocess
import sys

TRAILER = re.compile(r"^Signed-off-by: (.+) <([^<>\s]+@[^<>\s]+)>$", re.MULTILINE)
TRAILER_BLOCK = re.compile(r"(?:^|\n\n)((?:[A-Za-z][A-Za-z-]*: [^\n]+\n?)+)\s*$")


def check_revision_range(revision_range, cwd=None):
    result = subprocess.run(["git", "log", "--format=%H%x1f%an%x1f%ae%x1f%B%x1e", revision_range], cwd=cwd, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "git log failed")
    failures = []
    for record in result.stdout.split("\x1e"):
        if not record.strip():
            continue
        parts = record.strip("\n").split("\x1f", 3)
        if len(parts) != 4:
            failures.append("unknown: unable to parse commit metadata")
            continue
        commit_hash, author_name, author_email, message = parts
        block = TRAILER_BLOCK.search(message)
        trailers = TRAILER.findall(block.group(1)) if block else []
        if not any(name == author_name and email.casefold() == author_email.casefold() for name, email in trailers):
            failures.append(f"{commit_hash}: missing matching Signed-off-by for {author_name} <{author_email}>")
    return failures


def main(argv=None):
    parser = argparse.ArgumentParser(description="Verify author-matching DCO trailers")
    parser.add_argument("revision_range")
    args = parser.parse_args(argv)
    try:
        failures = check_revision_range(args.revision_range)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    for failure in failures:
        print(failure)
    if failures:
        return 1
    print("All commits have matching Signed-off-by trailers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

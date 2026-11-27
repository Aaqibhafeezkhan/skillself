import argparse
import re
import sys
from pathlib import Path

PATTERNS = (
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("private-key-header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("credential-assignment", re.compile(r"""(?i)\b(?:api[_-]?key|password|passwd|secret|token)\b\s*[:=]\s*(?:'([^'\r\n]{8,})'|"([^"\r\n]{8,})"|([A-Za-z0-9._~+/=-]{8,})(?=$|[\s,;)}\]]))""")),
    ("jwt-token", re.compile(r"\beyJ[A-Za-z0-9_-]{5,}\.[A-Za-z0-9_-]{5,}\.[A-Za-z0-9_-]{5,}\b")),
)


def mask_prefix(value):
    return value[:4] + "****"


def scan_file(path, display_path):
    try:
        data = path.read_bytes()
    except OSError:
        return []
    if b"\x00" in data:
        return []
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return []
    findings = []
    for number, line in enumerate(text.splitlines(), 1):
        for rule, pattern in PATTERNS:
            match = pattern.search(line)
            if not match:
                continue
            if rule == "credential-assignment":
                value = next(item for item in match.groups() if item is not None)
                if value.isidentifier():
                    continue
            else:
                value = match.group(0)
            findings.append(f"{display_path}:{number}:{rule}:prefix={mask_prefix(value)}")
    return findings


def scan_directory(directory):
    findings = []
    root = Path(directory)
    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.relative_to(root).parts:
            continue
        if any(part in {"__pycache__", ".venv", "venv"} for part in path.relative_to(root).parts):
            continue
        findings.extend(scan_file(path, path.relative_to(root).as_posix()))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description="Scan text files for common leaked-secret patterns")
    parser.add_argument("directory", type=Path)
    args = parser.parse_args(argv)
    if not args.directory.is_dir():
        print("directory does not exist: " + str(args.directory), file=sys.stderr)
        return 2
    findings = scan_directory(args.directory)
    for finding in findings:
        print(finding)
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

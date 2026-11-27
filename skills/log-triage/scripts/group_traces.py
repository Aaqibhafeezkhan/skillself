import argparse
import re
import sys
from collections import OrderedDict
from pathlib import Path

UUID = re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-8][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}\b")
TIMESTAMP = re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?\b")
HEX = re.compile(r"\b0x[0-9a-fA-F]{6,}\b")
ID_VALUE = re.compile(r"(?i)(\b[a-z][a-z0-9_-]*id\s*[=: ]\s*)[0-9a-f-]{1,}")
NUMBER = re.compile(r"\b\d{5,}\b")


def normalize(line):
    value = TIMESTAMP.sub("<TIMESTAMP>", line)
    value = UUID.sub("<UUID>", value)
    value = HEX.sub("<HEX>", value)
    value = ID_VALUE.sub(r"\1<NUM>", value)
    return NUMBER.sub("<NUM>", value)


def is_trace_start(line):
    return bool(re.search(r"(?:Exception|Error|Caused by:|Traceback \(most recent call last\))", line, re.IGNORECASE))


def read_groups(path):
    groups = OrderedDict()
    try:
        lines = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        raise RuntimeError(str(exc)) from exc
    current = []
    start_line = None

    def flush():
        nonlocal current, start_line
        if current:
            normalized = "\n".join(normalize(item) for item in current)
            if normalized not in groups:
                groups[normalized] = {"count": 0, "first_line": start_line}
            groups[normalized]["count"] += 1
        current = []
        start_line = None

    for line_number, line in enumerate(lines, 1):
        continuation = line.startswith((" ", "\t", "at ", "Caused by:", "\tat ", "File "))
        if is_trace_start(line):
            flush()
            start_line = line_number
            current = [line]
        elif current and continuation:
            current.append(line)
        elif current and not line.strip():
            current.append(line)
        else:
            flush()
    flush()
    return sorted(((value["count"], value["first_line"], trace) for trace, value in groups.items()), key=lambda item: (-item[0], item[1]))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Group normalized stack traces")
    parser.add_argument("log_file")
    args = parser.parse_args(argv)
    try:
        groups = read_groups(args.log_file)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    for count, first_line, trace in groups:
        print(str(count) + " | " + str(first_line) + " | " + trace.replace("\n", " / "))
    if not groups:
        print("No stack traces found.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

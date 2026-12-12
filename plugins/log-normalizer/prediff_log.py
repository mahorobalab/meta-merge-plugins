#!/usr/bin/env python3
"""MetaMerge official starter prediff plugin: masks ISO-8601 timestamps and UUIDs."""

import re
import sys

ISO_TS_RE = re.compile(
    r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?"
)
UUID_RE = re.compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
)


def normalize(text: str) -> str:
    text = ISO_TS_RE.sub("<TIMESTAMP>", text)
    text = UUID_RE.sub("<UUID>", text)
    return text


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1]:
        with open(sys.argv[1], "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    else:
        content = sys.stdin.read()

    sys.stdout.write(normalize(content))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""MetaMerge official starter prediff plugin: recursively sorts JSON keys."""

import json
import sys


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1]:
        with open(sys.argv[1], "r", encoding="utf-8", errors="replace") as f:
            raw = f.read()
    else:
        raw = sys.stdin.read()

    try:
        parsed = json.loads(raw)
        sys.stdout.write(json.dumps(parsed, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    except json.JSONDecodeError as exc:
        sys.stderr.write(f"Invalid JSON: {exc}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()

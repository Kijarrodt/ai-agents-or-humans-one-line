#!/usr/bin/env python3
"""Entry for make.fun: AI Agents or Humans: One Line — Who Earns More by 2027?

Writes one line picking a side (AI agents) with its sharpest reason
to /output/entry.txt. Stdlib only.
"""

import os
import sys
from pathlib import Path

LINE = "By 2027, AI agents will out-earn every human employee — and the only humans richer than them will be the ones who own them."

MAX_CHARS = 280


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    os.chmod(out, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to LINE
    # (guards against encoding surprises, e.g. the em dash in the line).
    if out.read_text(encoding="utf-8") != line:
        print("error: written file does not match LINE", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

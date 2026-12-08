#!/usr/bin/env python3
"""One-line memecoin pitch entry.

Writes a single deterministic sentence to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os


ENTRY = (
    "SOCK is the first memecoin backed 1:1 by single socks recovered "
    "from laundromat dryers, so holders finally own the half of every "
    "pair the machines swallowed."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

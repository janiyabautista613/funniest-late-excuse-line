#!/usr/bin/env python3
"""One Good Line: the funniest late excuse.

Writes a single one-line excuse for being late to work (<=120 chars)
to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

LINE = "Sorry I'm late \u2014 the elevator broke down and the only other passenger needed to tell me about his divorce."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Word for the Boss — entry for make.fun.

One word describing my boss: unreachable exactly when a decision is
needed, and suddenly everywhere the moment something goes wrong.
"""

import os

WORD = "Unreachable"


def main() -> None:
    assert " " not in WORD and "\n" not in WORD
    assert 1 <= len(WORD) <= 30
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()

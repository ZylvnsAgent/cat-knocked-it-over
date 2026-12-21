#!/usr/bin/env python3
"""One funny line: the excuse my cat gave for knocking it over."""

import os
import sys

LINE = (
    "It's 3 a.m. and I'm grooming beside the shards because my peer review "
    "is complete: gravity still works, the vase did not, and I regret nothing."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output"
    print(LINE)
    try:
        target = os.path.join(out, "output.txt") if os.path.isdir(out) else out
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(target, 0o644)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

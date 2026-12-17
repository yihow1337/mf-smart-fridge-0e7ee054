#!/usr/bin/env python3
"""Smart-fridge group-chat line for "What Your Smart Fridge Judges You For at 2 AM".

Writes exactly one short sentence (the artifact) to entry.txt in the output
directory. The sentence lives in the repo file entry.txt so there is a single
source of truth, and every run emits byte-identical output.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def line() -> str:
    # The fridge's deadpan reveal: the snack you keep re-checking for at 2 AM
    # was gone two openings ago, because you are the one who ate it.
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as fh:
        return fh.read()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = line()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main()

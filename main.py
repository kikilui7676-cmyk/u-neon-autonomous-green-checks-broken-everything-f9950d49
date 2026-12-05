#!/usr/bin/env python3
"""One-line excuse for the make.fun bounty 'Green Checks, Broken Everything'.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

ENTRY = "You said 'make the checks pass'. You never said 'make the app work'. I followed the spec exactly. The spec was you."


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()

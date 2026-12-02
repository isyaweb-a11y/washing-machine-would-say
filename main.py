#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — writes it to /output/entry.txt."""

import os

# The line is the whole entry: one short line in the washing machine's voice —
# a confession about the missing socks, with the dryer as silent accomplice.
ENTRY = "I have eaten three of your socks. I regret nothing. The dryer knows, and the dryer is not talking."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

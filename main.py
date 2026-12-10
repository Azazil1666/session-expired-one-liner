#!/usr/bin/env python3
"""Entry for 'Your Session Has Expired: The One-Line Version That Hurts' bounty.

Writes the winning one-liner to /output/entry.txt with no trailing newline.
"""

import os

# The joke in two parts: setup establishes the 30-min auto-save cadence,
# punchline reveals it ran 31 minutes ago (1 minute too late).
SETUP = "Your session expired -- the auto-save running every 30 minutes"
PUNCHLINE = " ran 31 minutes ago"


def main():
    line = SETUP + PUNCHLINE
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
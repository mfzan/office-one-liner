#!/usr/bin/env python3
"""Entry for make.fun's The Office One-Liner Open bounty.

Writes one joke about office life to /output/entry.txt. The program is
fully deterministic: every run writes the exact same line. It reads no
input files, takes no arguments, and makes no network calls.
"""

import os

SETUP = "The office plant is the only one here with a real growth plan"
TWIST = (
    "it got a bigger pot, a window seat, and HR still hasn't noticed "
    "it's not on payroll."
)

# The line is built from its two beats: the setup names the plant's
# promotion, the twist lands the payroll punchline.
JOKE = SETUP + " \u2014 " + TWIST

# The gate: /output/entry.txt must hold UTF-8 text of 1 to 280
# characters, not only whitespace, on a single line.
assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
assert JOKE.strip() == JOKE, "joke must not start or end with whitespace"
assert "\n" not in JOKE, "joke must be one line"


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(JOKE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

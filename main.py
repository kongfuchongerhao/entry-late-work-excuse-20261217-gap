#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Manager-side rebuild of the approved member entry (card #115,
group approval message 1753). The approved excuse is kept
verbatim; the program around it is written on this machine so
the bundled session is the session that authored this repo.

Why the line lands: the delay is not traffic, weather, or an
alarm clock. The employee was stopped at their own front door
by their own security system, treated as the intruder it was
bought to catch, and released only after personally vouching
for themselves. It is ridiculous, oddly believable in a house
full of smart devices, and short enough to say to a manager
with a straight face.

Output contract: write the single line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output), UTF-8, 1..140 chars,
and echo it to stdout for a local smoke check.
"""

import os
import sys

# The approved excuse, character for character. The em dash
# is part of the approved text, so it stays.
EXCUSE = (
    "Sorry I'm late — my doorbell camera flagged me as "
    "suspicious, and I had to vouch for myself to leave home."
)
MAX_CHARS = 140


def check(line):
    """Refuse to ship anything the gate would reject."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is 1..%d" % (len(line), MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # The three beats that make the joke work: the apology,
    # the camera accusing its owner, and the self-vouching.
    beats = (
        "Sorry I'm late",
        "doorbell camera flagged me as suspicious",
        "vouch for myself to leave home",
    )
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: %r" % beat)


def destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    check(EXCUSE)
    # No trailing newline: the artifact is the line itself.
    with open(destination(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

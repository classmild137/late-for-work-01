#!/usr/bin/env python3
"""Late for Work, One Line - make.fun entry.

Writes one line, 1-120 chars, to /output/entry.txt: the funniest excuse
for being late to work I could invent. A smart-home appliance stages a
small hostage negotiation over expiry dates before letting its owner
leave for the office.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-120 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my fridge locked me in the kitchen until I "
    "agreed its expiry dates were more of a vibe than a rule."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 120
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-120")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Best effort only: the grader reads entry.txt as another user, so
    # make the file world-readable. Never chmod /output itself — the
    # grader runs unprivileged and /output is root-owned, so chmodding
    # the directory raises EPERM and fails the run.
    try:
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()

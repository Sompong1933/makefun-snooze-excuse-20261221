#!/usr/bin/env python3
"""Write one snooze excuse to /output/entry.txt.

The excuse is a sleepy bargain with the alarm: five more minutes are
needed because a dream driving lesson has reached its delicate moment —
a goldfish learning to parallel park has just started checking his
mirrors, and abandoning him now would be unforgivable. No network, no
dependencies, standard library only.
"""

import os

PLEA = "Please, alarm, five more minutes"
DREAM = "I was dreaming I'd taught a goldfish to parallel park"
PUNCH = "and he just started checking his tiny mirrors"


def build_line() -> str:
    """Assemble the single entry line and enforce the contest caps.

    Caps from the bounty: one sentence in English, 1-200 characters,
    UTF-8, asking the alarm for five more minutes. The word checks
    below guard that bargain so a future tweak cannot quietly drop
    the plea or the punchline.
    """
    line = f"{PLEA}: {DREAM}, {PUNCH}."
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 200, len(line)
    assert "five more minutes" in line
    assert "goldfish" in line
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()

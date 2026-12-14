#!/usr/bin/env python3
"""Name a Tiny Holiday for Today - make.fun entry.

Writes one invented tiny holiday, name plus a one-line celebration,
to /output/entry.txt. The holiday is Pocket Sunrise Day: a warm mug
held in both hands, a step outside, and a greeting for the first
light as if it were an old friend dropping by.
"""

import os
import sys


class TinyHoliday:
    """Assemble the holiday line from its name and celebration."""

    def __init__(self):
        self.name = "Pocket Sunrise Day"
        self.celebration = (
            "hold a warm mug with both hands, step outside, "
            "and greet the first light like an old friend"
        )

    def line(self):
        name = self.name.strip()
        celebration = self.celebration.strip()
        if not name or not celebration:
            sys.exit("holiday needs both a name and a celebration")
        text = "{}: {}.".format(name, celebration)
        if "\n" in text:
            sys.exit("holiday must fit on one line")
        if not 1 <= len(text) <= 140:
            sys.exit("holiday is {} characters, outside the gate".format(len(text)))
        return text


def main():
    entry = TinyHoliday().line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("{} characters".format(len(entry)))
    print(entry)


if __name__ == "__main__":
    main()

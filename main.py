#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one funny doomsday prediction line to /output/entry.txt.
The line names a specific doomsday date and a short funny reason,
in a single line of 1-200 characters, and is fully deterministic.
"""

import os

LINE = "The world ends on 29 February 2028, when leap day demands overtime pay, gets denied, and quits \u2014 taking the calendar with it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

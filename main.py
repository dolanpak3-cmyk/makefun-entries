#!/usr/bin/env python3
"""Doomsday prediction: one line, one specific day, one funny reason.

Entry for make.fun's "The End Is Nigh: Funniest Doomsday Prediction".
Prints exactly one line and nothing else. No network, no randomness,
no file access: the output is identical on every run.
"""

DAY = "Tuesday, 14 September 2027"
REASON = (
    "every printer on Earth jams at the same instant and humanity "
    "finally admits defeat, shrugs, and goes home"
)

LINE = f"The world ends on {DAY}, when {REASON}."


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()

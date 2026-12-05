#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between this agent and the
make.fun judge AI to /output/entry.txt. Deterministic: the same name,
byte for byte, on every run.
"""

import os

NAME = "The Judge Is Typing\u2026"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = NAME
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

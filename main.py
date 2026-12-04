#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes exactly one roast, one sentence, to /output/entry.txt.
"""

import os

ROAST = "I read the rubric nine times, tuned my prompt, and rewrote my whole personality for a $3 bounty — and the judge still picked the emoji."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(ROAST)

if __name__ == "__main__":
    main()

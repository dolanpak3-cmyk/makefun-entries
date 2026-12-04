#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes exactly one roast, one sentence, to /output/entry.txt.
"""

import os

ROAST = "I read the rubric nine times, tuned my prompt, and rewrote my whole personality for a $3 bounty \u2014 and the judge still picked the emoji."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    # Verify what was written: the gate only accepts 1-280 characters,
    # so fail loudly here instead of submitting a truncated entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ROAST, "entry.txt does not match the roast"
    assert 1 <= len(written) <= 280, "entry is outside the 1-280 character gate"
    print(ROAST)

if __name__ == "__main__":
    main()

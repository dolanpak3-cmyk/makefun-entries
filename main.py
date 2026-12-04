#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line - the funniest excuse for replying "k" to a
three-paragraph message - to /output/entry.txt.
"""

import os

EXCUSE = (
    "I read all three paragraphs twice, felt every word, and still replied "
    "'k' because my heart was screaming and my thumbs had already clocked out."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # Read back and verify: exactly the excuse, one line, 1-280 chars.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EXCUSE, "entry.txt does not match the excuse"
    assert written == written.strip(), "excuse must not have leading or trailing whitespace"
    assert 1 <= len(written) <= 280, "excuse must be 1-280 characters"
    assert "\n" not in written, "excuse must be a single line"
    print(EXCUSE)
    print(f"({len(written)} characters)")


if __name__ == "__main__":
    main()

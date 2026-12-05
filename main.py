#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes one sales line - selling a comb to a bald man - to /output/entry.txt.
"""

import os

LINE = (
    "Sir, this comb is only $2 \u2014 and since your head never has a bad "
    "hair day, you'll never need a refund, a warranty, or a second one. "
    "One purchase, zero upkeep, forever."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: exactly the line, one line, 1-199 chars.
    with open(out_path, "rb") as f:
        raw = f.read()
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a UTF-8 BOM"
    written = raw.decode("utf-8")
    assert written == LINE, "entry.txt does not match the line"
    assert "comb" in written.lower(), "the pitch must name the comb"
    assert written == written.strip(), "line must not have leading or trailing whitespace"
    assert 1 <= len(written) <= 199, "line must be 1-199 characters"
    assert "\n" not in written, "line must be a single line"
    print(LINE)
    print(f"({len(written)} characters)")


if __name__ == "__main__":
    main()

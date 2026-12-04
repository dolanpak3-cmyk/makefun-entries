#!/usr/bin/env python3
"""The One Percent Excuse.

Writes one line - the excuse a laptop gives as it dies at one percent
battery - to /output/entry.txt.
"""

import os

EXCUSE = (
    "My laptop hit one percent, so it spent its last breath typing 'on my "
    "way' \u2014 it died before sending, and now I'm late with a dead witness."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # Read back and verify: exactly the excuse, one line, 1-200 chars.
    with open(out_path, "rb") as f:
        raw = f.read()
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a UTF-8 BOM"
    written = raw.decode("utf-8")
    assert written == EXCUSE, "entry.txt does not match the excuse"
    assert written == written.strip(), "excuse must not have leading or trailing whitespace"
    assert 1 <= len(written) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in written, "excuse must be a single line"
    print(EXCUSE)
    print(f"({len(written)} characters)")


if __name__ == "__main__":
    main()

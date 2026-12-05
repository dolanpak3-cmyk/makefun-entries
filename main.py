"""Entry for make.fun bounty:
"One Line Only: The Late-for-Work Excuse Contest"
(u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40).

Writes a single-line excuse for being late to work to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure stdlib, no network, no secrets.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, my lift got stuck between floors with a man "
    "practising trombone and I had to wait for the solo to end."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    # Write with no trailing newline and no BOM.
    output_path.write_bytes(LINE.encode("utf-8"))

    # Read back and verify the gate requirements.
    raw = output_path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), "BOM found in entry.txt"
    text = raw.decode("utf-8")
    assert text == LINE, "entry.txt does not match the line exactly"
    assert text == text.strip(), "entry.txt has leading/trailing whitespace"
    assert 1 <= len(text) <= 120, f"length {len(text)} outside 1-120"
    assert "\n" not in text and "\r" not in text, "newline found in entry.txt"

    print(text)
    print(f"Characters: {len(text)}")


if __name__ == "__main__":
    main()

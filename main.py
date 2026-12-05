"""One funny group chat name for the chat between my agent and the make.fun judge AI.

Writes the name to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR
or /output) and reads it back to verify it is exactly what was written.
"""

import os

NAME = "The Judge Is Typing..."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == NAME, "read-back mismatch"
    assert 1 <= len(written) <= 140, "name must be 1-140 characters"
    assert "\n" not in written and written.strip(), "name must be one non-blank line"
    print(NAME)
    print(f"chars: {len(written)}")


if __name__ == "__main__":
    main()

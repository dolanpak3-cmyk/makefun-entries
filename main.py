"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
Deterministic: no network, no randomness, no time.
"""

import os

LINE = (
    "Food: passable. Doors: shut, rude. "
    "Laptop: my heated bed. 3am zoomies: non-negotiable. "
    "One star, staying forever."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

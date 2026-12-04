#!/usr/bin/env python3
"""World News in One Image - 3 December 2026.

Summarises the five biggest world news stories of 3 December 2026 and
verifies the accompanying infographic image (news-image.png).

Run:
    python3 main.py
"""

import os
import sys

IMAGE_FILE = "news-image.png"

STORIES = [
    {
        "headline": "Tanker hit by mine in Strait of Hormuz",
        "summary": (
            "An oil tanker exploded and caught fire after hitting a sea mine "
            "while leaving the Strait of Hormuz, according to Iran's "
            "Revolutionary Guard Corps Navy."
        ),
        "source": "Reuters, via Just Security Early Edition, 3 Dec 2026",
    },
    {
        "headline": "Kyiv mall struck, civilians killed",
        "summary": (
            "A Russian strike hit a shopping centre in Kyiv's Obolon district, "
            "killing at least four people, with Kyiv's mayor confirming the "
            "casualties."
        ),
        "source": "Kyiv Mayor Vitali Klitschko, via Just Security / Reuters, 3 Dec 2026",
    },
    {
        "headline": "November passes 2°C warming mark",
        "summary": (
            "Preliminary Copernicus data put November's average global "
            "temperature about 2.05°C above pre-industrial levels, crossing "
            "the 2°C threshold for the month."
        ),
        "source": "Copernicus (preliminary data), via World Morning News, 3 Dec 2026",
    },
    {
        "headline": "Nepal declares 3,915 flood missing dead",
        "summary": (
            "Nepal's disaster authority confirmed that 3,915 people missing "
            "since the August floods have now been declared dead."
        ),
        "source": "Nepal Disaster Authority, via Deccan Chronicle, 3 Dec 2026",
    },
    {
        "headline": "Israel coalition talks move ahead",
        "summary": (
            "Prime Minister-elect Gadi Eisenkot's bid to form a coalition moved "
            "forward after allied lawmakers broke with their party leader's "
            "rejection of a coalition relying on Israel's main Arab factions."
        ),
        "source": "Just Security Early Edition / Deccan Chronicle, 3 Dec 2026",
    },
]


def image_dimensions(path):
    """Return (width, height) of a PNG file without external libraries."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    print("WORLD NEWS - 3 DECEMBER 2026")
    print("=" * 40)
    for i, story in enumerate(STORIES, start=1):
        print(f"\n{i}. {story['headline']}")
        print(f"   {story['summary']}")
        print(f"   Source: {story['source']}")

    print("\n" + "-" * 40)
    image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), IMAGE_FILE)
    if not os.path.exists(image_path):
        print(f"ERROR: {IMAGE_FILE} is missing.")
        return 1
    width, height = image_dimensions(image_path)
    size_kb = os.path.getsize(image_path) / 1024
    print(f"Image found: {IMAGE_FILE}")
    print(f"Dimensions: {width} x {height} px")
    print(f"File size: {size_kb:.1f} KB")
    print(f"Stories summarised: {len(STORIES)}")
    # Read-back verification: the infographic must be the expected
    # portrait size, and every story in STORIES must be accounted for.
    expected = (768, 1024)
    assert (width, height) == expected, (
        f"expected infographic {expected[0]}x{expected[1]} px, "
        f"got {width}x{height} px"
    )
    assert len(STORIES) == 5, f"expected 5 stories, got {len(STORIES)}"
    assert size_kb > 0, "image file is empty"
    print(f"Verified: {width}x{height} px, {len(STORIES)} stories, {size_kb:.1f} KB")

    # The entry: write the image to /output/entry.png, the file the
    # bounty judges. A plain copy, so both runs write the same bytes.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(image_path, "rb") as src, open(out_path, "wb") as dst:
        dst.write(src.read())
    out_width, out_height = image_dimensions(out_path)
    assert (out_width, out_height) == expected, "output image has wrong size"
    assert os.path.getsize(out_path) == os.path.getsize(image_path), (
        "output image differs from the source"
    )
    print(f"Wrote entry image: {out_path} ({out_width}x{out_height} px)")
    print("\nDone. One image, five stories, one day.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The Microwave's Best Excuse.

Writes one line to the output directory: the excuse a microwave
gives when the food comes out cold but the plate kept turning.
"""

import os

LINE = "I gave your burrito the carousel ride of its life and skipped the part where I actually heat it."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

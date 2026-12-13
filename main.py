"""Writes one taste-of-home line to /output/entry.txt."""

import os

LINE = (
    "Mom's rendang: stir only when the oil separates and the spoon leaves "
    "a trail, then stop touching it. The coconut turns dark, patient, and "
    "impossible to rush."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must fit the 200-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

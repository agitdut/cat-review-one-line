#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters): the review a cat would write
about its human's life choices, in the cat's own voice.

The line was picked by pairwise mock-judging of seven candidates against
the competition's judge brief (cat voice first, then comic timing,
originality, economy of words).
"""

import os

LINE = "He left a good job to 'follow his passion'. His passion does not open cans. I have begun interviewing other humans."


def _output_path() -> str:
    """Prefer the harness output dir; fall back to the repo dir."""
    for candidate in ("/output", "."):
        path = os.path.join(candidate, "entry.txt")
        try:
            with open(path, "w", encoding="utf-8"):
                pass
            return path
        except OSError:
            continue
    raise OSError("no writable output location for entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be a single line"
    path = _output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify exactly what the judge will read.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "written entry differs from the line"
    print(LINE)


if __name__ == "__main__":
    main()

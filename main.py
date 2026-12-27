#!/usr/bin/env python3
"""Write one excuse for a late reply to /output/entry.txt."""

import os

LINE = (
    "Sorry for the late reply — I read it and left it to future me, "
    "who turns out to be just me with less battery and more regret."
)


def main() -> None:
    # Gate checks, mirroring the contest rules: one line, 1-160
    # characters, no links or handles.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "http" not in LINE and "@" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

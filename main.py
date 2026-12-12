#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one line: an instant noodle pack's Yelp review of its owner.

Deterministic, standard-library only. Writes /output/entry.txt when
that directory is available, otherwise ./entry.txt. The line is
validated against the competition gate (1-199 characters, one line,
no leading/trailing whitespace, five-star rating prefix, no double
spaces) before anything is written.
"""
import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 I expired in March. At 2:14am he found me "
    "behind the rice, sniffed my seasoning, and pronounced us both "
    "'probably fine.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip()
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert LINE[:5] == "\u2605\u2606\u2606\u2606\u2606", "1-of-5 star prefix"
    assert "  " not in LINE, "no double spaces"
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

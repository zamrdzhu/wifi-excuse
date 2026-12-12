#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping — make.fun entry.

Writes one excuse line, in the router's own voice,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os

EXCUSE = (
    "Sorry, I blinked orange and played dead: 63 devices screaming, "
    "the doorbell livestreaming the porch, and next door's microwave "
    "reheating fish on my 2.4GHz channel."
)


def main() -> None:
    # Gate self-check: sealed scorer requires 1-200 characters,
    # not only whitespace. Fail loudly rather than ship invalid text.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()

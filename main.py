"""make.fun entry: The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one short morning note — the kind a person would actually stick on a
bathroom mirror for their kid, partner or housemate — to /output/entry.txt
(UTF-8). The sealed gate accepts 1 to 140 characters.
"""

import os
import sys

LINE = (
    "You don't have to be perfect today. You just have to be present. "
    "And wear shoes in the car."
)


def main() -> int:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars; gate wants 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())

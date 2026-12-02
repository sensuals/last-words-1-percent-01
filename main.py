#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
The phone kept the owner's location hidden from his wife for
one paused hour. Time is up at 1%: sharing resumes, her map
updates to the ex's driveway at 1:58 a.m., and the phone's
last word is a warning to run.
"""

import os

LINE = (
    "I kept your location hidden from your wife for one hour. "
    "Time's up at 1%. Her map updated: your ex's driveway, "
    "1:58 a.m. Run."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

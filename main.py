#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
The phone goes dark at 1% and warns that flickering back at 3%
is only its voltage recovering after shutdown, so even its
resurrection is a rounding error.
"""

import os

LINE = (
    "At 1% I'm going dark. If I flicker back at 3%, don't "
    "celebrate: that's my voltage recovering. Even my "
    "resurrection is a rounding error."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

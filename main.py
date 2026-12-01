#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
The farewell is built from what a dying phone actually does: it dims
its screen, drops the 5G radio, and whispers in Low Power Mode.
"""

import os

LINE = (
    "I dimmed my own screen at 20%, dropped the 5G at 10%, and "
    "whispered in Low Power Mode for hours. You never noticed. "
    "That is the whole relationship."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

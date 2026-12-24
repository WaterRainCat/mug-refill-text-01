#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message (max 159 chars) from an empty desk
coffee mug to its owner at 3 PM, begging for a refill.
"""

import os
import sys

MESSAGE = (
    "hey. your mug. 3pm, bone-dry since 9, watching you nod off "
    "in a muted meeting. refill me now or i tell the team you "
    "volunteered to host the holiday party."
)


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()

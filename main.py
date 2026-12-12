#!/usr/bin/env python3
"""Write the router's one-line excuse for dropping the connection."""

import os

LINE = (
    "I'm a $20 router with two antennas and 40 dependents; when the "
    "neighbour's microwave started screaming on my 2.4GHz channel, "
    "I didn't drop your call, I resigned mid-shift."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

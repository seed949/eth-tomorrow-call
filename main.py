#!/usr/bin/env python3
"""Write one line: the sharpest ETH price call for tomorrow.

ETH fades toward $1,380. It lost its $1,464 high and sits near its 24h
low while BTC holds $47k, so sellers own the tape. The call is invalid
if ETH closes above $1,465.
"""
import os

ENTRY = "ETH fades toward $1,380 tomorrow — it lost $1,464 and sits near its 24h low while BTC holds $47k, so sellers own the tape; invalid if ETH closes above $1,465."

# The entry is one line, exactly 158 characters, with no trailing newline.
# Direction plus catalyst plus an exact invalidation level: a fade call
# with a target below the 24h low and an invalidation above the 24h high.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 240 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

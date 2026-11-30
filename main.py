"""One Word Monday entry.

Writes exactly one word to /output/entry.txt.
"""

import os

# The word: "Unpaused" -- the weekend was life on pause; Monday is
# the moment it unpauses, all at once, ready or not.
WORD = "Unpaused"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()

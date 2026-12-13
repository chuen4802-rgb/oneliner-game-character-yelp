#!/usr/bin/env python3
"""Write the one-line Yelp review entry."""

import os

ENTRY = (
    "★☆☆☆☆ One star. He hoarded 87 mega-potions for the final boss, "
    "then let this knight die to a level-3 slime because "
    "'we might need them later.' Later is my funeral."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

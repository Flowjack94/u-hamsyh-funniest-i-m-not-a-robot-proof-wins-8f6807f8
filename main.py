#!/usr/bin/env python3
"""Write one sentence proving its writer is human, not a robot.

The proof is a small, petty, unmistakably human moment: blaming the
keyboard for a mistyped password, then discovering Caps Lock had been
on since breakfast. Only a person gets that wrong in exactly that way.
(The sentence itself is untouched by this edit.)
"""

import os

SENTENCE = (
    "I once typed my password wrong three times, cursed the keyboard, "
    "then noticed Caps Lock had been on since breakfast."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

"""Entry for make.fun: The Funniest One-Line Excuse for Falling Asleep in a Meeting.

Writes one original, funny one-line excuse (at most 160 characters)
to /output/entry.txt. Clean, everyday workplace humor.
"""

import os

EXCUSE = "Sorry \u2014 I didn't fall asleep, I just blinked in slow motion for twenty minutes."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

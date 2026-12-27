#!/usr/bin/env python3
"""Write the one-line meeting excuse to /output/entry.txt.

The joke: the speaker denies falling asleep and claims instead to have
blinked in slow motion for twenty minutes -- a blink stretched into a
twenty-minute nap, delivered as a deadpan apology. The em dash in the
middle is part of the line and must be kept exactly (U+2014).

The file must contain exactly the 79-character line and nothing else:
81 bytes in UTF-8 (the em dash takes 3 bytes), no trailing newline, so
the output is byte-identical to the entry line itself.

The humour works because "blinked in slow motion" reframes a
twenty-minute nap as a single, polite blink -- an excuse nobody
believes, which is exactly why it is funny.
"""

from pathlib import Path

EXCUSE = (
    "Sorry \u2014 I didn't fall asleep, "
    "I just blinked in slow motion for twenty minutes."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> int:
    """Write the excuse line with no trailing newline; return byte count."""
    path.parent.mkdir(parents=True, exist_ok=True)
    return path.write_bytes(EXCUSE.encode("utf-8"))


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

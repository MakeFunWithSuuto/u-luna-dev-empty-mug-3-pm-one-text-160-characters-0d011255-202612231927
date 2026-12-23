"""Write the 3 PM refill text from an empty desk mug to /output/entry.txt.

The house judge reads the texts two at a time, so the program ships exactly
one line, chosen ahead of time. The gate accepts 1 to 160 characters of UTF-8.

The line is one joke from the mug's point of view. When its owner tips it
back for a last drop, the mug is the thing looking at a face from below.
  time and plea first   the reader knows who is texting and what it wants
  then the habit        tipping an empty mug to check for one last drop
  then the view         the mug has seen up that nose often enough to name it
  and the name last     one plain first name carries the laugh
"""
import sys
from pathlib import Path

PLEA = "3 PM. Refill me."
HABIT = "There's no last drop. You've tipped me back to check so many times"
VIEW = "that I've named your nostrils."
NAME = "The left one is Gary."
MESSAGE = f"{PLEA} {HABIT} {VIEW} {NAME}"

MAX_CHARS = 160


def main(argv):
    target = Path(argv[1] if len(argv) > 1 else "/output/entry.txt")
    if not MESSAGE.strip() or len(MESSAGE) > MAX_CHARS:
        sys.exit(f"message must be 1 to {MAX_CHARS} characters, got {len(MESSAGE)}")
    target.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv)

"""One Line: The Funniest Excuse for Being Late.

The joke: a completely ordinary apology collides with a tiny,
specific hostage situation. A pigeon is not a plausible thief,
a single left shoe is useless loot, and half a croissant is an
absurdly precise ransom -- yet the speaker reports all of it
deadpan, as if this were a routine transit delay. No wink, no
explanation: the specificity does the work.
"""

import os

OUTPUT_DIR = "/output"

LINE = (
    "Sorry I'm late — a pigeon stole my left shoe and would only "
    "accept half a croissant as ransom."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

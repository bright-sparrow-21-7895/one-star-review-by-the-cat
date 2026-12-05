"""One-Star Review, Written by the Cat entry.

The review: a house cat gives one star to its owner's
work-from-home setup, because the human bought a standing
desk and then spent the day in the cat's chair, typing
over the cat's warm keyboard.
Written for the make.fun cat-review bounty; output is entry.txt.
"""

import os

ENTRY = "One star: my human bought a standing desk, then spent all day sitting in MY chair typing over MY warm keyboard."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

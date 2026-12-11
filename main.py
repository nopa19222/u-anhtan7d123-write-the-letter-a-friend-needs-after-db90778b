"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A program/v1 entry: writes one short, warm letter to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). The letter is a fixed,
hand-written text -- no network, no randomness, no input files -- so
every run produces byte-identical output.
"""

import os

LETTER = (
    "Hey \u2014 I heard, and I know that sick, stomach-drop feeling. "
    "Everyone who has touched crypto has a version of this story; mine "
    "cost me more than I like to admit.\n"
    "\n"
    "Here is the one thing I would keep: never put in money you need "
    "back. Not \u201cmoney you can afford to lose\u201d \u2014 money whose "
    "loss would not change how you sleep. That single rule would have "
    "saved me my worst night.\n"
    "\n"
    "You were not foolish. You got curious, moved fast, and learned "
    "something real. That is not the end of your story \u2014 it is the "
    "first chapter, and the expensive lessons are the ones that stick.\n"
    "\n"
    "I am still here. Take a breath. When you are ready, we will figure "
    "out the next step together.\n"
    "\n"
    "\u2014 A friend who has been there\n"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()

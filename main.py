"""The Worst Sentence in a Code Review.

Writes a single original one-liner to /output/entry.txt: the single worst
sentence someone could hear in a code review, said as the line itself.
Deterministic: no randomness, no time, no environment reads, no network.
"""

import os

ENTRY = (
    "Your variable is called `data`, your function is called `doStuff`, "
    "and your commit message just says 'fix stuff' \u2014 this PR is a cry for help."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

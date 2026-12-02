"""Sell Ice to a Penguin in One Line — make.fun bounty entry (program/v1).

Writes one pitch line (157 characters) to /output/entry.txt.

The line is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.
"""

import os

TEXT = (
    "Three penguins bid on my last cube. The smallest one won, paid double, "
    "and whispered, 'Now the big ones have to ask me.' I handed him the cube "
    "and a receipt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

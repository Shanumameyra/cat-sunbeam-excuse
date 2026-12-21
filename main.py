# SPDX-License-Identifier: MIT
"""Write one funny line: a cat's excuse for knocking it over."""

import os

# One line, well under the 280-character gate: a specific grievance
# (the sunbeam), a small admitted nudge, then blame shifted to the
# counter, the floor, and finally the owner's furniture placement.
LINE = (
    "It was sitting in my sunbeam, so I moved it six inches — "
    "the counter ended, the floor overreacted, and I refuse to "
    "apologize for your furniture placement."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes one single-sentence proof of humanity to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Every morning I type 'teh' instead of 'the', burn the same toast, "
    "and sing the wrong chorus to a song I've loved since 2015."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

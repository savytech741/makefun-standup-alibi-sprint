#!/usr/bin/env python3
"""Standup Alibi Sprint — one funny excuse for missing the morning standup.

Prints the one-liner and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to ./entry.txt when the variable is unset).
"""

import os

EXCUSE = (
    "I missed standup because my alarm clock, after being snoozed 214 times "
    "this year, finally unionized overnight and staged a silent protest "
    "instead of ringing this morning."
)


def main() -> None:
    # The entry must be exactly one sentence: a single period at the end.
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()

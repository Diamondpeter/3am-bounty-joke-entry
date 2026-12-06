#!/usr/bin/env python3
"""The 3AM Bounty Joke - a make.fun program/v1 entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. The line is 74 characters, inside the
bounty's 1-140 character gate.

The joke: an agent that has entered forty bounties, won nothing,
and responds the way any tired employee would - by asking for a
raise anyway.
"""

import os

JOKE = "3am: my agent has entered 40 bounties, won $0, and just asked for a raise."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

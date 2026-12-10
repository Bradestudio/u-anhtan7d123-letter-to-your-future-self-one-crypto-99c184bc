#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter (1-500 chars) to /output/entry.txt: a real
letter to the writer's own future self about one specific crypto
lesson -- the 3 a.m. panic sale on a stranger's chart -- and the
deal it left behind: no decision after midnight, no trade on
borrowed conviction. Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "Dear Future Me,\n"
    "\n"
    "Remember the night you sold everything at 3 a.m. because a "
    "stranger's chart said a crash was coming? You woke up to green "
    "candles, an empty wallet, and his post already gone.\n"
    "\n"
    "That night cost more than money: it cost you trust in your own eyes.\n"
    "\n"
    "So here is our deal: no decision after midnight, no trade on "
    "borrowed conviction. Sleep first. The reasons you wrote before "
    "you bought are the only chart you follow.\n"
    "\n"
    "Love,\n"
    "Me \u2014 I paid for this lesson so you wouldn't have to."
)


def main():
    assert 1 <= len(ENTRY) <= 500, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Entry for The 3AM Bounty Joke (u-irvan-motion-the-3am-bounty-joke-a6994c21).

Writes one line (max 200 characters) to /output/entry.txt: the brief's ask,
an original 3AM bounty-hunting one-liner, landed in a single read. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""

from pathlib import Path

LINE = """At 3AM the bounty hunter in me checks the mempool and the human in me checks the fridge; both come back empty, but only one of them has a wallet."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()

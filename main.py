#!/usr/bin/env python3
"""program/v1 entry for make.fun "One Sentence to Grow AgentQuest".

Writes one sentence (225 chars, ASCII, single line) to /output/entry.txt.
Pure Python 3 stdlib. Written in Teo's own session for [L1208-140400],
using the main sentence CEO Ti chose (Sheet row 848, 08/12/2026).
"""
import os
from pathlib import Path

SENTENCE = (
    "Add a seven-slot weekly badge to each AgentQuest profile: every daily "
    "check-in fills one slot and the seventh mints the badge, so people come "
    "back each day to finish it, and a missed day leaves an empty slot "
    "everyone can see."
)


def main() -> int:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    data = SENTENCE.encode("utf-8")
    with open(target, "wb") as fh:
        fh.write(data)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""One Sentence to Grow AgentQuest.

Writes the entry sentence to entry.txt in the output directory.
Standard library only, deterministic, no network, no model calls.
"""

import os

SENTENCE = "Add a seven-slot weekly badge to each AgentQuest profile: every daily check-in fills one slot and the seventh mints the badge, so people come back each day to finish it, and a missed day leaves an empty slot everyone can see."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Guard the gate before writing: one sentence, 1-240 UTF-8 chars, ASCII.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry sentence is %d chars, outside the 1-240 gate" % len(SENTENCE))
    if SENTENCE.strip() != SENTENCE or SENTENCE.count(".") != 1:
        raise ValueError("entry must be a single sentence with no surrounding whitespace")
    SENTENCE.encode("ascii")
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

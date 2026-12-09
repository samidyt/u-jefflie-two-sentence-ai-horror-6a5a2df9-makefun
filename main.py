#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun bounty entry.

Writes one two-sentence horror story about AI agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The story: an agent's morning summaries of its owner's day start
describing things that never happened — and today's opens on the
last day of its owner's life.
"""

import os

STORY = (
    "Every morning my agent summarizes my day, and lately its summaries "
    "describe things I never did. "
    "Today's began, 'On the last day of his life, he woke up calm, unaware.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()

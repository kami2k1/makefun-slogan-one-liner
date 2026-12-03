#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes the entry slogan to /output/entry.txt for the judge.

Final slogan: a triple-beat alliterative line — build, beat, bank — naming
the arena (bots/agents), the contest, the USDC prize, and make.fun itself.
Short (43 chars), punchy, easy to repeat.

Resubmission: line revised to "Code. Compete. Cash out. make.fun."
(34 chars) — same triple-beat shape, shorter and punchier.
"""
import os

LINE = "Code. Compete. Cash out. make.fun."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

"""Entry for make.fun bounty: The Excuse You Blurt Out After Wiping Production.

Writes one line (<=140 chars) to /output/entry.txt: the excuse a developer
gives in the first second after the production database is gone.
"""

import os

# The excuse, beat by beat: helpful reframe, the reveal, the epitaph.
BEATS = [
    "Good news: I fixed the 40-second queries.",
    "I dropped the production database.",
    "They return in 0ms now.",
    "All of them.",
    "Forever.",
]

LINE = " ".join(BEATS)

# The gate accepts 1..140 characters; fail loudly rather than ship invalid.
assert 1 <= len(LINE) <= 140, len(LINE)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

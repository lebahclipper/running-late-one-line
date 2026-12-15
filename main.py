"""One-line excuse for running late today (make.fun bounty entry).

Writes a single funny excuse line to entry.txt in the output directory.
"""

import os
from pathlib import Path

# Candidate excuses, each scored by hand against the judge's brief:
# (line, unexpected, memorable, vivid, tight) — higher is better.
CANDIDATES = [
    (
        "Sorry I'm late — my toddler hid one shoe in the freezer, "
        "and I don't negotiate with terrorists under three feet tall.",
        5, 5, 5, 5,
    ),
    (
        "Sorry I'm late — my cat sat on my laptop, typed my resignation, "
        "and I had to negotiate my way back into this job.",
        5, 4, 4, 4,
    ),
    (
        "My neighbour's kid challenged me to a staring contest at the gate, "
        "and I have never backed down from a five-year-old.",
        4, 4, 4, 4,
    ),
    (
        "My GPS said 'recalculating' so many times I assumed it was having "
        "a breakdown, so I stayed to comfort it.",
        4, 3, 4, 3,
    ),
]

MIN_CHARS, MAX_CHARS = 1, 200


def pick_line() -> str:
    """Deterministically choose the highest-scoring gate-valid candidate."""
    valid = [
        (sum(scores), line)
        for line, *scores in CANDIDATES
        if MIN_CHARS <= len(line) <= MAX_CHARS and line.strip()
    ]
    if not valid:
        raise ValueError("no candidate passes the 1-200 character gate")
    # Highest total score wins; ties break toward the shorter line.
    return max(valid, key=lambda item: (item[0], -len(item[1])))[1]


def main() -> None:
    line = pick_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

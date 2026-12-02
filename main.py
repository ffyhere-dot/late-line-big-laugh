"""Late Line, Big Laugh — make.fun entry.

Writes one funny late-to-work excuse to /output/entry.txt (or
./output/entry.txt when run locally without a sandbox /output
directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (each a different premise, judged
# against the winner study in ~/workspace/makefun/winner-study-20261202.md:
# concrete anchor, 2-3 step escalation, ending on a specific personal
# cost, first person, straight-faced believable):
# 1. "My smart lock updated itself at 8:15 and forgot my face. I spent
#    40 minutes locked out of my own house, arguing with a doorbell."
# 2. "My GPS rerouted me into a parade at 8:40. I spent 22 minutes
#    behind a marching band, and the tuba player waved me in like I
#    belonged."
# 3. "I spilled coffee on my laptop at 8:05 and IT told me to bury it
#    in rice. I'm late, and my laptop now smells like a burrito."
# 4. "Our building ran a fire drill at 8:55 and I evacuated with 300
#    people, one carrying a ficus like a baby. I stayed to see how it
#    ended."
# 5. "The elevator stopped at 8:47 with a man rehearsing his wedding
#    vows. I got out at 9:20, emotionally invested in a stranger's
#    marriage."
# Winner: #1. Fresh (no traffic/alarm/dog stock excuse) with concrete
# anchors (8:15, 40 minutes) and a three-step escalation — update,
# forgot my face, locked out — ending on a specific humiliating cost:
# arguing with a doorbell. The punchline lands on a concrete word,
# and a boss in 2026 could genuinely hear this one. #2 is charming but
# the payoff ("waved me in") is a shrug, not a cost. #3 ends on a
# smell, not a consequence. #4's second sentence ("I stayed to see how
# it ended") tells the joke instead of showing it. #5's ending
# ("emotionally invested") is an abstract feeling, not a concrete cost.
LINE = (
    "My smart lock updated itself at 8:15 and forgot my face. "
    "I spent 40 minutes locked out of my own house, arguing with a doorbell."
)

MAX_CHARS = 140

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-140 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        # Char-by-char comparison: report the first differing position
        # instead of only dumping both strings, so a one-character
        # drift (e.g. a stray space from the LINE split) is locatable.
        diff_pos = next(
            (i for i, (a, b) in enumerate(zip(written, LINE)) if a != b),
            min(len(written), len(LINE)),
        )
        print(
            f"error: entry.txt content mismatch at char {diff_pos}: "
            f"expected {LINE[diff_pos:diff_pos + 1]!r}, "
            f"got {written[diff_pos:diff_pos + 1]!r}",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

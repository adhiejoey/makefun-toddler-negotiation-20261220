#!/usr/bin/env python3
"""The Half Is Still Awake.

A toddler's bedtime negotiation, written to entry.txt.
Python 3 standard library only; deterministic, no network.
"""

import os
from pathlib import Path

# The negotiation, in the order a three-and-a-half-year-old argues it:
# state the age, dismiss the rule, then produce the loophole.
AGE_CLAIM = "I three and a half, Mama."
RULE_DISMISSED = "Bedtime is for babies."
LOOPHOLE = "The half is still awake."

MAX_CHARS = 120


def build_line() -> str:
    """Join the three beats of the argument into one line."""
    return " ".join([AGE_CLAIM, RULE_DISMISSED, LOOPHOLE])


def main() -> None:
    line = build_line()
    assert "\n" not in line, "the negotiation must stay one line"
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    # The loophole has to land last, with nothing after it: that is
    # the whole joke, and a toddler would never add a footnote.
    assert line.endswith("still awake."), "the half must get the last word"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

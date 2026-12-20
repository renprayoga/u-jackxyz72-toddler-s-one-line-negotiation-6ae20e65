"""Toddler's One-Line Negotiation — entry.

Task: one funny line, at most 120 characters, that a toddler says
while negotiating bedtime, vegetables, or one more story with a
parent. A judge compares entries head to head on (in order) being
on-subject, real toddler voice, a joke that lands on one read,
freshness, and staying truly one line.

Strategy: the early field leans on animal deals (a dinosaur stomping
first, a bear still awake), blaming the peas, and counting loopholes
("that one didn't count", "half asleep counts"). The fresh,
irrefutable toddler move is turning the parent's own rule back on
them: "listen to your tummy" is a real instruction parents give, and
a toddler obeying it literally — complete with the polite script
"no thank you" that toddlers are taught at the table — leaves the
parent with no counter-argument. Beans keep it off the crowded
broccoli/peas track.

The program is O(1): one constant, no network, no randomness, no
input. It validates the gate locally (UTF-8, 1-120 characters, one
line, not whitespace-only), writes the line byte-exactly to
/output/entry.txt, then re-reads it to prove no stray newline or
truncation crept in.
"""

from __future__ import annotations

import os

# Revised after a first run at 97 characters: cut the padding
# ("I should always", the trailing "please"), opened with the
# toddler's "But you said", and gave the tummy its own quoted voice
# — the animism is what makes it sound like a real child, and the
# payoff now lands on the final word, "beans".
ENTRY = "But you said listen to my tummy, and my tummy said, 'No thank you, beans.'"

MAX_CHARS = 120


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt does not match the entry")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

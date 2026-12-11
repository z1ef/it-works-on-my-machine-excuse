#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single excuse — the line that comes right after "it works
on my machine" when it very clearly does not work anywhere else — to
/output/entry.txt. Deterministic: the line is a literal in this file,
no network, no randomness, no reads from outside the repository.

The line is a specific confession, not a generic bug joke: it names
the exact thing that differed (the .env from March), the exact hour
it broke (2 a.m.), and the exact person watching (the CTO, deploy
dying on the big screen).
"""

import os

ENTRY = (
    "It works on my machine \u2014 my laptop still has the .env from "
    "March that Jenkins deleted at 2 a.m. while the CTO watched the "
    "deploy die on the big screen."
)


def main() -> None:
    text = ENTRY
    # Built-in self-checks (gate: UTF-8 text, 1-200 chars, not only
    # whitespace, single line, no trailing newline).
    # Output is exactly 151 characters, one line, no trailing newline.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

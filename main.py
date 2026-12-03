#!/usr/bin/env python3
"""The One Percent Excuse — a laptop's last words at 1% battery.

The gate allows 1 to 200 characters, so the line is kept well inside
that window; the guard below enforces it rather than trusting the edit.
"""

MAX_LEN = 200

LINE = "I warned you at twenty percent. I begged at ten. At one percent, I am simply disappointed in you."

# The entry is exactly one line: strip any stray whitespace and refuse
# to print anything that would break the one-line, 1-200 char gate.
text = LINE.strip()
assert 1 <= len(text) <= MAX_LEN, "line outside the 1-200 character gate"
assert "\n" not in text, "line must be a single line"

print(text)

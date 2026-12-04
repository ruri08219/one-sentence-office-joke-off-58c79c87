#!/usr/bin/env python3
"""One-sentence office joke entry for make.fun.

Writes the chosen joke to /output/entry.txt.
Standard library only.

Revision notes (reviser pass):
- CHOSEN kept, tightened: the quoted out-of-office message drops the
  filler "I am" ("On leave, will not read this") -- same contradiction,
  snappier quote, 147 -> 139 chars, still inside the 105-155 budget.
- RUNNER-UP rejected, not swapped: "my only blocker was the stand-up"
  is a familiar meta-joke premise and its punchline ("attend more
  stand-ups") is predictable once the premise is set. The chosen joke's
  turn -- the boss replies to a message that says "will not read this"
  by ordering it read -- is the more original, less modal premise, and
  its punchline lands on the last word ("back").
- Validation strengthened: no sentence-ending '.', '!' or '?' may appear
  before the final character (catches "9 a.m."-style abbreviation traps
  and stray extra sentences), the text must end with exactly one '.',
  and newlines / double spaces are rejected.
"""

import os
import tempfile

JOKE = (
    "I set my out-of-office to 'On leave, will not read this,' "
    "and my boss replied within a minute: "
    "'Noted \u2014 please read this when you're back'."
)

RUNNER_UP = (
    "In stand-up I said my only blocker was the 9 a.m. stand-up, and my "
    "manager nodded, wrote it down, and assigned me an action item: "
    "attend more stand-ups."
)


def main():
    text = JOKE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("joke must be 1-199 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if "  " in text:
        raise ValueError("joke must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("joke must end with a single '.'")
    if text.count(".") != 1:
        raise ValueError("joke must contain exactly one '.', got %d" % text.count("."))
    for mark in ("!", "?"):
        if mark in text:
            raise ValueError("joke must not contain %r" % mark)
    if any(ch in ".!?" for ch in text[:-1]):
        raise ValueError("joke must be exactly one sentence")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print("wrote %d chars" % len(text))


if __name__ == "__main__":
    main()

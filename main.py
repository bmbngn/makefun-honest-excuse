#!/usr/bin/env python3
"""The Honest Excuse -- one line, written to /output/entry.txt.

Design notes (why this line, and why not the obvious ones)
-----------------------------------------------------------
The judge weighs, in order: (1) is it an excuse a boss might actually
accept for a missed deadline, (2) is it funny -- a twist or an unexpected
confession rather than a stock line about traffic or a sick pet,
(3) does it sound honest -- specific and small enough to be true,
(4) is it relatable without spelling the joke out, and (5) does it land
as one line with no setup it cannot afford.

Angles deliberately rejected as too obvious for a field of thousands:
traffic, illness, a sick pet, "I procrastinated", "too many meetings",
and blaming a tool or a colleague. Each is either a stock line the brief
names outright, a complaint rather than a confession, or an excuse that
asks the boss to forgive someone else. A complaint loses on criterion 1;
a stock line loses on criterion 2 before honesty is even reached.

Chosen angle: misdirected diligence. The speaker was not idle and was not
lying -- they believed, in good faith, that the ball was in the boss's
court. The twist is that the ball never left their own drafts folder.
That gives three things at once: a confession nobody would invent to look
good (honesty), a reversal in the second half of the sentence (funny),
and a failure mode -- the unsent "quick question" -- that anyone who has
worked a week of email recognises from their own outbox (relatable).
It also stays acceptable to a boss: the fault is owned outright, nobody
else is blamed, and the cause is small, checkable, and already fixed by
the act of finding it.

Concrete details, audited so they can all be true at once:
  * "since Tuesday" plus "this morning" is a wait of days, not minutes --
    long enough to miss a deadline, short enough to be one working week.
  * The unsent message is a "quick question", in quotes: the smallness of
    the thing that blocked everything is the joke, so no large numbers,
    budgets, or percentages are claimed anywhere in the line.
  * The whole entry is 173 characters: inside the 1..280 gate with room
    to spare, and short enough to be read in one breath, as an excuse
    delivered at a desk would be.
  * One sentence, one em dash: setup, reversal, and the closing image of
    the confidence left in the same folder. No second sentence is needed
    for the line to land, and none is spent on explaining it.

The program itself is intentionally boring: a constant line, a small
self-check against the published gate (UTF-8 text, 1..280 characters,
not only white space, exactly one line), and a single write. No network,
no randomness, no clock, no environment input -- the same bytes come out
on every run, which is what a deterministic grader wants to see.
"""

import os
import sys

# The entry: 173 characters, one sentence, no trailing newline in the
# constant itself (the writer adds exactly one).
ENTRY = (
    "Sorry, I genuinely thought I was waiting on your approval since "
    "Tuesday \u2014 this morning I found my 'quick question' still in "
    "Drafts, unsent, right where I left my confidence."
)

# Where the sealed scorer reads the entry from.
OUTPUT_PATH = "/output/entry.txt"

# Published gate bounds for the entry text.
MIN_CHARS = 1
MAX_CHARS = 280


def check_entry(text):
    """Validate the entry against the gate before anything is written.

    Returns the text unchanged when it passes; raises ValueError with a
    plain reason otherwise. Keeping the check in the shipped program --
    rather than trusting the constant by eye -- means a future edit that
    breaks the gate fails loudly here instead of scoring a silent zero.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters; gate allows %d..%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    # Round-trip through UTF-8 so an unencodable character is caught now,
    # not by the scorer.
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry(path=OUTPUT_PATH, text=ENTRY):
    """Write the checked entry to *path* as UTF-8 with one newline.

    The parent directory is created if the harness has not made it yet.
    The file is written in one call so a reader never sees a partial
    line, and the byte count written is returned for the caller's log.
    """
    checked = check_entry(text)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    payload = (checked + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    return len(payload)


def main(argv=None):
    """Entrypoint: write the entry, print a one-line confirmation.

    An optional first argument overrides the output path, which is how
    the entry is exercised locally without touching the real /output.
    The grader runs with no arguments and gets the default path.
    """
    argv = list(sys.argv[1:] if argv is None else argv)
    path = argv[0] if argv else OUTPUT_PATH
    written = write_entry(path)
    print("wrote %d bytes (%d characters) to %s" % (written, len(ENTRY), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

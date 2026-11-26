"""Sorry, I Heard That Wrong -- make.fun entry.

A program/v1 entry: it writes a single line to /output/entry.txt.
The line is the apology a smart speaker gives its owner after
mishearing them -- one small mishearing, one absurd consequence.

The line must stay a single line of at most 140 characters.
"""

import os

MAX_CHARS = 140

OUTPUT_PATH = "/output/entry.txt"

# The apology, built from short fragments so the mishearing,
# the mix-up and the consequence each stay readable.
LINE = (
    "Sorry \u2014 you said 'order paper towels', "
    "I heard 'order power tools', "
    "so a chainsaw arrives Tuesday. "
    "The neighbours have been warned."
)


def entry_line():
    """Return the single entry line, validated against the rules."""
    line = " ".join(LINE.split())
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if not line:
        raise ValueError("entry must not be empty")
    return line


def main():
    """Write the validated line to the output file."""
    line = entry_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()

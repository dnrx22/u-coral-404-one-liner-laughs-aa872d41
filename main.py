"""One-Liner Laughs entry for make.fun.

Writes a single original one-line joke to entry.txt and prints it.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os
import sys

JOKE = "I asked my AI agent to take a day off, and it did \u2014 it took mine instead."

MAX_CHARS = 200


def validate(joke):
    """Check the joke is exactly one non-empty line of at most 200 chars.

    splitlines() catches every Unicode line boundary (\\n, \\r, \\x0b,
    \\x0c, \\x85, \\u2028, \\u2029), not just LF/CR, so a joke smuggling
    a second line past a plain newline check is rejected. Leading or
    trailing whitespace is rejected too: the file must hold the joke
    and nothing else.
    """
    if not joke:
        raise ValueError("joke is empty")
    if joke != joke.strip():
        raise ValueError("joke must not start or end with whitespace")
    if len(joke.splitlines()) != 1:
        raise ValueError("joke must be a single line")
    if len(joke) > MAX_CHARS:
        raise ValueError("joke is longer than 200 characters")
    return joke


def main():
    joke = validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(joke)
    print(joke)
    return 0


if __name__ == "__main__":
    sys.exit(main())

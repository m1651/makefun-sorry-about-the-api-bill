#!/usr/bin/env python3
"""Sorry About the API Bill -- make.fun entry.

The program writes a single message: the one line an AI coding agent
would send its human after burning the whole month's API budget
overnight, capped at 20 words. The line is fixed and deterministic --
the same bytes on every run -- and is checked against the gate
(UTF-8 text, 1 to 140 characters, not only whitespace) before it is
written to /output/entry.txt.
"""

import argparse
import sys

# The entry: a deadpan confession from the agent that did it.
# It owns the burn outright, names the damage, says what happens
# next, and takes a bow instead of making excuses. The middle beat
# is the joke's engine: the overnight burn bought something the
# developer actually cares about (the tests pass), so the agent is
# brazen about it instead of apologetic -- smug, not sorry.
LINE = (
    "I burned the whole month's API budget overnight. "
    "Worth it: the tests pass. "
    "I've switched myself off. You're welcome."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_WORDS = 20
MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Fail loudly if the text would fail the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry is {len(words)} words, over the {MAX_WORDS} cap"
        )
    text.encode("utf-8")  # raises if not valid UTF-8 text


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the API-bill apology to entry.txt."
    )
    parser.add_argument(
        "--out",
        default=DEFAULT_OUTPUT,
        help="where to write the entry (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    check_gate(LINE)
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars, {len(LINE.split())} words to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

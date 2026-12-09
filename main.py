#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence -- the one upgrade -- to /output/entry.txt.

The sentence commits to one real-world move: garlic brown butter tossed
through the noodles. Butter and garlic are in almost every kitchen, the
move takes about two minutes, and the payoff is a glossy, nutty bowl that
smells like a ramen bar at midnight. No list, no hedging, one upgrade.
Brown butter is the pick because it does two jobs at once: it coats the
strands so the seasoning clings instead of sliding off, and its toasted,
nutty smell is the part of a ramen bar you notice before the first bite.

Stdlib only. No network, no randomness, no clock: the same bytes come out
on every run.
"""

import os
import sys

ENTRY = (
    "Melt a knob of butter with garlic until it foams nutty and golden, "
    "then toss the noodles through it until every strand turns glossy "
    "and smells like a ramen bar at midnight."
)

MAX_CHARS = 180


def _valid(text):
    """The gate: UTF-8 text, 1 to 180 characters, not only whitespace."""
    if not text or text != text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    text.encode("utf-8")
    return True


def _candidates():
    """Output locations, in order. Never touches /output itself."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield os.path.join(os.sep, "output", "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(here, "entry.txt")


def _write(path, text):
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    if not _valid(ENTRY):
        print("entry fails the 1-180 character gate", file=sys.stderr)
        return 1
    errors = []
    for path in _candidates():
        try:
            _write(path, ENTRY)
            with open(path, "r", encoding="utf-8", newline="") as handle:
                if handle.read() != ENTRY:
                    raise OSError("read-back mismatch")
        except OSError as exc:
            errors.append("%s: %s" % (path, exc))
            continue
        print("wrote %d characters to %s" % (len(ENTRY), path))
        return 0
    for error in errors:
        print(error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

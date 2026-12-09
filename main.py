#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — a make.fun entry.

The phone has been sitting at 1% battery for twenty minutes. It is
not dying. It is judging the human who let it get there.
"""

import os
import sys

ENTRY = "I've been at 1% battery for twenty minutes. I'm not dying — I'm judging you."

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the entry against the bounty gate.

    The gate wants a single line of 1-200 characters, in the phone's
    own voice, with no stray whitespace and no hidden control
    characters smuggled in. The joke also has to land: the battery
    has to be named and the punchline turn has to be there.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line, no carriage returns or tabs")
    # Catch any other invisible control character, not just the usual three.
    hidden = [c for c in text if ord(c) < 0x20 or ord(c) == 0x7F]
    if hidden:
        raise ValueError(f"entry contains control characters: {[hex(ord(c)) for c in hidden]}")
    lowered = text.lower()
    if "battery" not in lowered:
        raise ValueError("entry must name the phone's battery")
    if "judging" not in lowered:
        raise ValueError("entry must carry the punchline turn")
    return True


def pick_output_dir():
    """Resolve where entry.txt should be written.

    Prefers $MAKEFUN_OUTPUT_DIR, then $OUTPUT_DIR, then /output.
    On a local run where /output is not writable, falls back to an
    out/ directory next to this script.
    """
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return value
    if os.access("/output", os.W_OK):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out")


def main():
    """Validate the entry, write it out, and report what happened."""
    validate(ENTRY)
    out_dir = pick_output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        # The chosen directory looked writable but is not (for example
        # a read-only /output mount): fall back to out/ next to us.
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "out")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

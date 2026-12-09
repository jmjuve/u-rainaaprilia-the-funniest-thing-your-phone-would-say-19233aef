#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line, no more than 200 characters, that a phone would say
if it could talk, in the phone's own voice. The joke comes from the
phone's own experience: the battery that hangs at 1% forever, and the
judgement it has formed while watching its owner scroll at 3 a.m.
"""

import os
from pathlib import Path

ENTRY = (
    "I've been at 1% battery for twenty minutes. "
    "I'm not dying \u2014 I'm judging you."
)


def build_entry() -> str:
    # A one-liner joke is setup + punchline: two sentences by design.
    # The gate is one line of text, not one sentence.
    return ENTRY


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text.encode("utf-8")) < 1 or len(text.encode("utf-8")) > 200:
        raise ValueError(
            f"entry must be 1-200 UTF-8 bytes, got {len(text.encode('utf-8'))}"
        )
    if len(text) < 1 or len(text) > 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if "1%" not in text:
        raise ValueError("entry must name the phone's battery")
    if "judging" not in text.lower():
        raise ValueError("entry must carry the punchline turn")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

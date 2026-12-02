#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse (<= 280 characters) to /output/entry.txt.
The excuse is a fixed, hand-written line: no network, no randomness, no
external input. The gate requires UTF-8 text of 1 to 280 characters, so the
program checks the length before writing and refuses to write anything
longer.
"""

import os
import sys

EXCUSE = (
    "I spent forty minutes drafting a reply worthy of your three "
    "paragraphs, then dropped my phone down three flights of stairs and "
    "the only key that still worked was k - which, honestly, is still the most "
    "generous review your essay was ever going to get."
)

MAX_CHARS = 280


def main() -> int:
    text = EXCUSE.strip()
    if not text:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: excuse is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review - make.fun entry.

The reviewer is a dog, the subject is its automatic feeder, and the
verdict runs on dog priorities: dinner is welcome, but a meal that
arrives without begging wastes the dog's finest skill, and no amount
of sad face has ever talked the machine into a second dinner. Four
stars, with the missing star explained by the punchline.

Writes the single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only, no network, deterministic: local runs write
byte-identical output, sha256 4b452071...f1142 for entry.txt.
"""

import os
import pathlib
import sys

ENTRY = (
    "★★★★☆ Automatic feeder: dinner arrives without begging, "
    "ruining begging, my finest skill. Docked one star: my saddest "
    "face has never produced a second dinner."
)


def check_gate(text):
    """Mirror the competition gate: UTF-8, 1-200 chars, one line."""
    if not text.strip():
        return "entry is blank"
    if "\n" in text or "\r" in text:
        return "entry must be one line"
    if len(text) > 200:
        return "entry is %d characters, over the 200 limit" % len(text)
    text.encode("utf-8")
    return None


def main():
    problem = check_gate(ENTRY)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = (ENTRY + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        print("written entry.txt does not match", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (target, len(ENTRY)))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

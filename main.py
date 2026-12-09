#!/usr/bin/env python3
"""Write the cacio e pepe noodle upgrade to /output/entry.txt.

The entry is one sentence and one upgrade: a packet of instant
noodles given the cacio e pepe treatment, so it eats like a
restaurant bowl. The program uses only the standard library, takes
no input, touches no network, and writes the same bytes on every
run.
"""

import os
import sys

LIMIT = 180

ENTRY = (
    "Give the packet the cacio e pepe treatment: Pecorino, cracked "
    "black pepper and starchy noodle water, tossed until every strand "
    "gleams with cheese and pepper."
)


def valid(text):
    """Check a candidate against the competition gate: 1-180 chars,
    one line, no control characters, exactly one sentence, has letters."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > LIMIT:
        return False
    if not text.strip():
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    if text.count(".") != 1 or not text.endswith("."):
        return False
    return any(ch.isalpha() for ch in text)


def self_test():
    """Run the gate over edge cases; True when all behave as expected."""
    cases = [
        ("", False),
        ("   ", False),
        ("x" * 181, False),
        ("y" * 179 + ".", True),
        ("first line\nsecond line", False),
        ("with\ttab", False),
        ("9876543210", False),
        ("One sentence. Two sentences.", False),
        (ENTRY, True),
        ("q.", True),
        ("w.", True),
        (
            "Give the packet the cacio e pepe treatment: Pecorino, "
            "cracked black pepper and starchy noodle water, tossed "
            "until every strand gleams with cheese and pepper.",
            True,
        ),
    ]
    bad = 0
    for candidate, want in cases:
        got = valid(candidate)
        if got != want:
            bad += 1
            print("FAIL %r -> %s (want %s)" % (candidate[:50], got, want))
        else:
            print("ok   %r -> %s" % (candidate[:50], got))
    print("%d/%d self-tests passed" % (len(cases) - bad, len(cases)))
    return bad == 0


def main(argv):
    """Write the entry, or run the self-test with --self-test."""
    if "--self-test" in argv:
        return 0 if self_test() else 1
    if not valid(ENTRY):
        print("entry fails the gate", file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)
    with open(target, "rb") as handle:
        if handle.read() != data:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print("wrote %s (%d characters, %d bytes)" % (target, len(ENTRY), len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

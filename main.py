#!/usr/bin/env python3
"""Write one instant-noodle upgrade line to /output/entry.txt.

The line gives a single packet of instant noodles the cacio e pepe
treatment: Pecorino, cracked black pepper and starchy noodle water,
tossed until every strand gleams. One named restaurant technique,
one clear upgrade, no list of extras. Stdlib only. Deterministic:
the same line every run, no randomness, no network, no reads
outside this file.
"""

import os
import sys

MAX_CHARS = 180

# The line is built from three fragments so its shape is visible in
# the code: the move, the ingredients, and the payoff.
_FRAG_HEAD = "Give the packet the cacio e pepe treatment: "
_FRAG_MIDDLE = "Pecorino, cracked black pepper and starchy noodle water, "
_FRAG_TAIL = "tossed until every strand gleams with cheese and pepper."

LINE = _FRAG_HEAD + _FRAG_MIDDLE + _FRAG_TAIL


def gate_ok(text):
    """True when text passes the make.fun gate for this bounty."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if text.strip() == "":
        return False
    if "\n" in text or "\r" in text:
        return False
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            return False
    return any(ch.isalpha() for ch in text)


def run_self_tests():
    """Gate edge cases: each (candidate, expected) pair must match."""
    cases = [
        ("", False),                                  # empty
        ("   ", False),                               # whitespace only
        ("x" * 181, False),                           # over the 180 limit
        ("y" * 180, True),                            # exactly at the limit
        ("one line\ntwo lines", False),               # two lines
        ("tab\there", False),                         # control character
        ("1234567890", False),                        # no letters at all
        (LINE, True),                                 # the entry itself
        (" a ", True),                                # short but valid
        ("z", True),                                  # single letter
        ("Give the packet the cacio e pepe treatment: "
         "Pecorino, cracked black pepper and starchy noodle water, "
         "tossed until every strand gleams with cheese and pepper.",
         True),                                       # same line, rebuilt
    ]
    failures = 0
    for candidate, expected in cases:
        got = gate_ok(candidate)
        mark = "ok  " if got == expected else "FAIL"
        if got != expected:
            failures += 1
        print("%s %-60r -> %s (want %s)" % (mark, candidate[:60], got, expected))
    print("%d/%d self-tests passed" % (len(cases) - failures, len(cases)))
    return failures == 0


def output_dir():
    """Directory the entry goes in: MAKEFUN_OUTPUT_DIR, else /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return chosen
    return "/output"


def write_entry():
    """Validate the line, write it, read it back byte for byte."""
    if not gate_ok(LINE):
        raise SystemExit("gate check failed for the entry line")
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = LINE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        back = handle.read()
    if back != payload:
        raise SystemExit("read-back mismatch: entry.txt differs from the line")
    print("wrote %s (%d chars, %d bytes)" % (target, len(LINE), len(payload)))


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        sys.exit(0 if run_self_tests() else 1)
    write_entry()

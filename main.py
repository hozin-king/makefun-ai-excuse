#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun entry (program/v1).

Writes one line (76 chars) to /output/entry.txt.
Deterministic, no network, no randomness, no secrets.
"""

import os

ENTRY = "I hallucinated a deadline extension and then confidently cited it to myself."


def valid_entry():
    """True only if the entry satisfies the gate: 1-240 chars, one line, not blank."""
    return (
        1 <= len(ENTRY) <= 240
        and ENTRY.strip() != ""
        and "\n" not in ENTRY
    )


def self_test():
    """Small self-test: gate check + round-trip through a temp dir."""
    import tempfile

    assert valid_entry(), "ENTRY fails the 1-240 char gate"
    assert len(ENTRY) == 76, f"expected 76 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "ENTRY must be a single line"
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        main()
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            assert f.read() == ENTRY, "round-trip mismatch"
    print("self-test OK: 76 chars, gate passes, round-trip matches")


def main():
    if not valid_entry():
        raise SystemExit("invalid entry: must be 1-240 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    import sys

    if "--self-test" in sys.argv:
        self_test()
    else:
        main()

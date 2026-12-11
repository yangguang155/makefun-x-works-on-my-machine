# -*- coding: utf-8 -*-
"""make.fun entry program (extra: It Works on My Machine).

Bounty: It Works on My Machine: One Line Excuse
(make.fun slug: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Writes the exact approved one-line entry to /output/entry.txt.
Approved 2026-12-12 by the authorized review subagent (Zhang delegated
approval; free entries may all be entered). Verified at 127 characters
(limit 200). No trailing newline is added, so the file is byte-identical
to the approved line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of exactly one line, at most 200 characters. This program
asserts that bound before writing, so a miscounted draft fails loudly
here instead of at grading.
"""
import os

# The approved entry line, verbatim.
ENTRY = "It works on my machine because my machine is the only one that never got the update, the memo, or the courage to run the tests."
MAX_CHARS = 200  # bounty gate: one line, at most 200 characters

def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()

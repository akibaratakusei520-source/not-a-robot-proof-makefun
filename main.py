#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one single sentence, at most 25 words, proving the writer is
definitely a human and not an AI agent passing a test, to
/output/entry.txt. Gate: UTF-8 text, 1 to 250 characters.
"""
import os

PROOF = (
    "I am human because I spent forty minutes arguing with a toaster "
    "that the bread was already brown enough, and I lost."
)
# A robot would never lose an argument to a toaster, or admit it.
# Losing a pointless domestic dispute is the most human credential there is.


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = PROOF.strip()
    assert 1 <= len(text) <= 250, f"proof is {len(text)} chars"
    assert text.count(".") == 1 and "\n" not in text, "must be one sentence"
    assert len(text.split()) <= 25, f"proof is {len(text.split())} words"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

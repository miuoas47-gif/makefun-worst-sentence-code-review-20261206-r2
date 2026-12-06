#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one line to the output directory: the single worst sentence
someone could hear in a code review, said as the line itself.
No input, no network, no clock, no randomness: byte-identical every run.
"""
import os

SENTENCE = (
    "The test you added passes, and it would also pass "
    "if you deleted the entire feature."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # The grader reads /output as a different user, so the file must be
    # world-readable by the time we exit; makedirs default (0777 & ~umask)
    # already leaves the directory enterable.
    path = os.path.join(out_dir, "sentence.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

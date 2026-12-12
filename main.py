#!/usr/bin/env python3
"""Deliver the dog's one-line Yelp review to the make.fun grader.

The review itself lives in entry.txt beside this script, so the text
can be proofread without touching code. Running this file copies that
text into the grader's output directory ($MAKEFUN_OUTPUT_DIR, or
/output when the variable is unset), sets a plain 0644 mode, and then
proves the delivered file is byte-for-byte the source. As a last
guard it decodes the result as UTF-8 and enforces the contest gate:
between 1 and 199 characters, with some non-whitespace among them.

Only os and shutil from the standard library are used. The grading
sandbox is a bare Python image with this repository mounted
read-only, so nothing here writes next to the script or depends on
third-party packages or system fonts.
"""

import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 199


def read_bytes(path):
    with open(path, "rb") as handle:
        return handle.read()


def check_gate(raw, label):
    """Decode raw as UTF-8 and enforce the 1-199 non-blank gate."""
    review = raw.decode("utf-8")
    if not MIN_CHARS <= len(review) <= MAX_CHARS or not review.strip():
        raise SystemExit(
            "%s is %d characters; the gate allows %d-%d non-blank"
            % (label, len(review), MIN_CHARS, MAX_CHARS)
        )
    return review


def deliver():
    # Validate the source before copying, so an over-long or blank
    # review fails fast instead of landing in the output directory
    # and only being caught after the fact.
    source_bytes = read_bytes(SOURCE)
    check_gate(source_bytes, "source review")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")

    shutil.copyfile(SOURCE, destination)
    os.chmod(destination, 0o644)

    delivered_bytes = read_bytes(destination)
    if delivered_bytes != source_bytes:
        raise SystemExit("delivered entry.txt differs from the source review")

    review = check_gate(delivered_bytes, "delivered review")
    print("delivered %d-character review to %s" % (len(review), destination))


if __name__ == "__main__":
    deliver()

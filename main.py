"""Aica Human Review.

A make.fun entry for "u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b".

Deterministic and standard-library only: validates the entry text,
runs a strengthened self-check on its specifics (exact length, required
details in order, no tabs, terminal star rating), and writes it to
``/output/entry.txt`` (falling back to ``./output/entry.txt`` when
``/output`` is not writable, e.g. on a local run).
"""

import os
from pathlib import Path

ENTRY = 'Great graphics, terrible battery: needs eight hours in bed, leaks from the eyes at sad songs, and knees start squeaking at thirty. ★★☆☆☆'

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 180
EXPECTED_LENGTH = 136
REQUIRED = ['Great graphics', 'eight hours in bed', '★★☆☆☆']


def validate(text):
    """Reject anything that is not one clean, single-spaced line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must use single spaces only")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(text)}"
        )
    return text


def self_check(text):
    """Pin the exact final text so an accidental edit fails loudly."""
    validate(text)
    assert len(text) == EXPECTED_LENGTH, f"expected {EXPECTED_LENGTH} chars"
    positions = [text.index(detail) for detail in REQUIRED]
    assert positions == sorted(positions), "required details out of order"
    assert text.endswith("★★☆☆☆"), "entry must end with the star rating"
    assert len(text.split()) >= 10, "entry looks truncated"
    assert text.count("★") == 2 and text.count("☆") == 3, "rating must be 2/5"


def main():
    self_check(ENTRY)
    data = (validate(ENTRY) + "\n").encode("utf-8")
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_bytes(data)
        out_path = OUTPUT_PATH
    except OSError:
        # Fallback for local runs where /output is not writable.
        out_path = Path(os.getcwd()) / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(data)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()

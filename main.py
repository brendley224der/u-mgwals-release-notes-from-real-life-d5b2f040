#!/usr/bin/env python3
"""Release Notes From Real Life — writes one changelog line to /output/entry.txt.

Pure Python standard library. Deterministic: the same single line on every run.
"""

import os

LINE = (
    "v1.2.0 \u2014 Fixed: chair no longer doubles as a wardrobe. "
    "Known issue: clean laundry has relocated to the floor and filed a "
    "complaint. [BUG-0119]"
)

MAX_CHARS = 160


def validate(text):
    """Gate: 1-160 characters of UTF-8 text, not only whitespace, one line.

    Also rejects leading/trailing whitespace: a stray space would waste
    characters and the judge reads the line exactly as submitted.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")
    return text


def main():
    line = validate(LINE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d/%d chars to %s" % (len(line), MAX_CHARS, path))


if __name__ == "__main__":
    main()

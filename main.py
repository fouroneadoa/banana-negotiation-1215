"""Banana Negotiation - one-line excuse for missing the 9 AM call."""

import os

ENTRY = (
    "Sorry \u2014 at 8:47 a toddler locked himself in our shared bathroom; "
    "I negotiated through the door with a banana."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def validate_entry(text):
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 120, "entry must be 1 to 120 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")
    return text


def main():
    validate_entry(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

"""Cat's Out-of-Office — one-line auto-reply written by the cat.

Sharpened draft: the cat reframes the vacationing human as its servant
and itself as the actual owner, reviews the sender's email through the
only lens that matters (does it contain a box?), and will be occupying
the keyboard until the servant returns.
"""

import os

ENTRY = (
    "My servant is on vacation, so I, the actual owner, am in charge. "
    "I've reviewed your email, found no box in it, and will be sitting "
    "on the keyboard until they return."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    # The gate reads UTF-8 text; make sure the line round-trips cleanly.
    text.encode("utf-8").decode("utf-8")
    return text


def main():
    line = validate(ENTRY)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

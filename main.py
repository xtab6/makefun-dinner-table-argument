"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence (an unpopular food opinion) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate: the file must be UTF-8 text of 1 to 180 characters, a single
line, not only white space. The entry below is 125 characters, 24
words, one sentence.

Stdlib only. Deterministic: no network, no clock, no randomness.
Cleans only the contents of the output folder, never the folder
itself, then writes the entry and reads it back to assert it.
"""

import os
import shutil
import sys

ENTRY = (
    "Cutting your spaghetti is the only honest way to eat it, and "
    "twirling it is just showing off for people who already like you."
)

MAX_CHARS = 180
MAX_WORDS = 25  # the judge brief caps the line at 25 words


def validate_entry(text):
    """Enforce the competition gate before anything is written."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate allows 1-%d" % (len(text), MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "entry is %d words, judge brief allows at most %d"
            % (len(words), MAX_WORDS)
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    return text


def clean_output_dir(output_dir):
    """Remove only the contents of the output folder, never the folder."""
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main():
    entry = validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clean_output_dir(output_dir)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == entry, "read-back mismatch: wrote %r, read %r" % (
        entry,
        written,
    )
    assert 1 <= len(written) <= MAX_CHARS
    print("wrote %s (%d characters)" % (target, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

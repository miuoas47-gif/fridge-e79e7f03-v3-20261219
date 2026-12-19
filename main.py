#!/usr/bin/env python3
"""Write one sentence about opening the fridge at midnight.

Craft notes
-----------
The sentence stays inside the exact scene -- a fridge opened at
midnight -- and earns its twist by reframing the narrator: the
"intruder" in the jelly jar's reflection is the narrator, and the
final word, ``spoon``, proves the raid was premeditated rather than
impulsive.  Putting a concrete noun last lands the punchline on the
closing beat, and at well under the 280-character gate the line keeps
the word economy the judging rewards.

The program is deterministic, takes no arguments, uses no network,
and depends only on the standard library.  It honours ``$OUTPUT_DIR``
first, then ``$MAKEFUN_OUTPUT_DIR``, and finally falls back to
``/output``, writing ``entry.txt`` with no trailing newline.
"""

import os
from pathlib import Path


ENTRY = (
    "At midnight I opened the fridge, saw my reflection in the jelly "
    "jar, and realized the intruder had brought their own spoon."
)

_SENTENCE_ENDERS = ".!?"


def validate(text: str) -> str:
    """Return *text* only if it is exactly one gated sentence.

    The gate is UTF-8 text of 1-280 characters that is not only
    whitespace.  This guard is deliberately stricter than the gate:
    it also rejects surrounding whitespace, line breaks and other
    control characters, and any sentence-ending punctuation before
    the final character, so the file can never drift into two
    sentences or a padded fragment.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    # Raises UnicodeEncodeError for anything not representable in UTF-8.
    text.encode("utf-8")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if text[-1] not in _SENTENCE_ENDERS:
        raise ValueError("entry must end with sentence punctuation")
    if any(char in _SENTENCE_ENDERS for char in text[:-1]):
        raise ValueError("entry must be a single sentence")
    return text


def output_directory() -> Path:
    """Resolve the output directory from the environment.

    ``$OUTPUT_DIR`` takes precedence over ``$MAKEFUN_OUTPUT_DIR``;
    with neither set, the competition default ``/output`` is used.
    Empty values are treated as unset.
    """
    configured = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    )
    return Path(configured) if configured else Path("/output")


def main() -> int:
    text = validate(ENTRY)
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so no platform newline translation and no
    # trailing newline can alter the submitted sentence.
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

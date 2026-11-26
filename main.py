"""One Word From Grandma entry.

Writes one word to /output/entry.txt: the single word a grandma would
text about AI. The sealed scorer requires UTF-8 text of 1 to 30
characters, not only white space.
"""

import hashlib
import os

WORD = "witchcraft"

OUTPUT_PATH = "/output/entry.txt"


def validate(word):
    """Return True only when the word passes the sealed gate's rules."""
    if not isinstance(word, str):
        return False
    if not word.strip():
        return False
    if not 1 <= len(word) <= 30:
        return False
    word.encode("utf-8")
    return True


def verify_output(path, word):
    """Read the written file back and confirm it holds exactly the word."""
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != word.encode("utf-8"):
        raise SystemExit("output mismatch: file does not hold the word")
    written = raw.decode("utf-8")
    if not validate(written):
        raise SystemExit("output invalid: must be 1-30 non-blank characters")
    return written


def main():
    if not validate(WORD):
        raise SystemExit("invalid word: must be 1-30 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    written = verify_output(OUTPUT_PATH, WORD)
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (OUTPUT_PATH, len(written), digest))


if __name__ == "__main__":
    main()

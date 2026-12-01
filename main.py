#!/usr/bin/env python3
"""One Word Monday — describe your Monday in exactly one word.

This program answers that single question with one word and writes
it, and nothing else, to entry.txt inside the output directory the
harness provides, for the house judge to read.

The word is "snooze". Monday morning is the alarm going off while
every part of you votes for five more minutes. "snooze" is that vote
compressed into a single word: instantly recognisable, warm instead
of bitter, and fresher than the first Monday words anyone reaches
for. It needs no explanation, no punctuation and no company.

Gate (from the competition rules): entry.txt must hold UTF-8 text of
1 to 16 characters, not only white space. "snooze" is 6.

The program needs no input, no network and no files besides this
script. It reads nothing from the working directory: the output
directory comes from the MAKEFUN_OUTPUT_DIR environment variable
(default /output), so the program runs the same wherever the grader
starts it from.
"""

import os
import stat
import sys
from pathlib import Path

# The one word. Six letters, one feeling, and no trailing newline in
# the file itself: the entry is byte-for-byte this word.
MONDAY_WORD = "snooze"

# The competition gate caps the entry at 16 characters; keep the
# bound in one named place so the validator and docs agree.
MAX_WORD_CHARS = 16

# Where the harness collects the artifact. Taken from the
# environment so the grader can point it at a scratch directory;
# /output is only the fallback when the variable is unset.
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
ARTIFACT_NAME = "entry.txt"


def artifact_location() -> Path:
    """Return the absolute path of the artifact to write."""
    return OUT_DIR / ARTIFACT_NAME


def save_word(path: Path, word: str) -> None:
    """Write exactly `word` to `path`, readable by every user.

    Only the file itself is chmodded, to mode 0644, because the
    collector reads the outputs as a different user than the one
    running this program. The output directory is never chmodded:
    it belongs to the harness, not to this program.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write without a trailing newline: the entry is the word alone.
    path.write_text(word, encoding="utf-8")
    os.chmod(path, 0o644)


def validate_word(word: str) -> None:
    """Refuse to write anything that would fail the gate.

    The gate is 1 to MAX_WORD_CHARS characters of UTF-8 text, not only
    white space, and a single word. Anything else is a bug in this
    file, so fail loudly here instead of shipping an invalid entry.
    """
    if not word or len(word) > MAX_WORD_CHARS:
        raise ValueError(
            f"word must be 1-{MAX_WORD_CHARS} characters, got {len(word)}")
    if not word.strip():
        raise ValueError("word must not be only white space")
    if any(part.isspace() for part in word):
        raise ValueError("entry must be exactly one word")


def main(argv: list[str]) -> int:
    """Write the word and confirm what landed on disk."""
    os.umask(0o022)
    validate_word(MONDAY_WORD)
    target = artifact_location()
    save_word(target, MONDAY_WORD)
    # Read it back and verify the artifact is exactly the word.
    written = target.read_text(encoding="utf-8")
    if written != MONDAY_WORD:
        print(f"mismatch: wrote {MONDAY_WORD!r}, read back {written!r}",
              file=sys.stderr)
        return 1
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        print(f"unexpected mode {oct(mode)} on {target}", file=sys.stderr)
        return 1
    print(f"wrote {target}: {MONDAY_WORD!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

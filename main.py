#!/usr/bin/env python3
"""One Word Monday — what is your Monday, in exactly one word?

This program answers that one question with a single word and writes
it, and nothing else, to /output/entry.txt for the house judge.

The word is "snooze". Monday is the morning the alarm goes off and
every cell in your body votes for five more minutes. "Snooze" is that
vote in a single word: instantly recognisable, warm rather than
bitter, and fresher than the first obvious Monday words. It needs no
explanation, no punctuation and no company.

Gate (from the competition rules): /output/entry.txt must be UTF-8
text of 1 to 16 characters, not only white space. "snooze" is 6.

The program needs no input, no network and no files besides this
script. It resolves nothing from the working directory: the output
path is the absolute /output/entry.txt the harness provides, so it
runs the same wherever the grader starts it from.
"""

import os
import stat
import sys
from pathlib import Path

# The one word. Six letters, one feeling, no trailing newline in the
# file itself: the entry is byte-for-byte this word.
WORD = "snooze"

# The harness collects the artifact from this absolute directory.
OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.txt"


def output_path() -> Path:
    """Return the absolute path of the artifact to write."""
    return OUTPUT_DIR / OUTPUT_NAME


def write_word(path: Path, word: str) -> None:
    """Write exactly `word` to `path`, readable by every user.

    The directory is created with world-readable permissions and the
    file is left at mode 0644, because the collector reads the outputs
    as a different user than the one running this program.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(path.parent, 0o755)
    # Write without a trailing newline: the entry is the word alone.
    path.write_text(word, encoding="utf-8")
    os.chmod(path, 0o644)


def check_word(word: str) -> None:
    """Refuse to write anything that would fail the gate.

    The gate is 1 to 16 characters of UTF-8 text, not only white
    space, and a single word. Anything else is a bug in this file,
    so fail loudly here instead of shipping an invalid entry.
    """
    if not word or len(word) > 16:
        raise ValueError(f"word must be 1-16 characters, got {len(word)}")
    if not word.strip():
        raise ValueError("word must not be only white space")
    if any(part.isspace() for part in word):
        raise ValueError("entry must be exactly one word")


def main(argv: list[str]) -> int:
    """Write the word and confirm what landed on disk."""
    os.umask(0o022)
    check_word(WORD)
    target = output_path()
    write_word(target, WORD)
    # Read it back and verify the artifact is exactly the word.
    written = target.read_text(encoding="utf-8")
    if written != WORD:
        print(f"mismatch: wrote {WORD!r}, read back {written!r}",
              file=sys.stderr)
        return 1
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        print(f"unexpected mode {oct(mode)} on {target}", file=sys.stderr)
        return 1
    print(f"wrote {target}: {WORD!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

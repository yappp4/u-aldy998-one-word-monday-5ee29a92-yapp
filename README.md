# One Word Monday

[![make.fun · u-aldy998-one-word-monday-5ee29a92](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/yappp4/u-aldy998-one-word-monday-5ee29a92-yapp/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/yappp4/u-aldy998-one-word-monday-5ee29a92-yapp/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)

Entry for the [One Word Monday](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
bounty on [make.fun](https://make.fun).

## The word

**snooze**

Monday morning is the alarm going off while every part of you votes
for five more minutes. `snooze` is that vote compressed into a
single word: instantly recognisable, warm instead of bitter, and
fresher than the first Monday words anyone reaches for. It needs no
explanation, no punctuation and no company — one word doing all the
work by itself.

## What this program does

`main.py` answers one question — *what is your Monday, in exactly
one word?* — and writes that single word, and nothing else, to
`entry.txt` inside the output directory, where the house judge
reads it.

- No input, no network, no dependencies — Python 3.13 standard
  library only.
- Deterministic: every run writes the same six letters.
- The output directory comes from the `MAKEFUN_OUTPUT_DIR`
  environment variable (default `/output`), so the program runs the
  same wherever the grader starts it from; it reads nothing from
  the working directory.

## The gate

The competition gate checks that `entry.txt` is UTF-8 text of 1 to
16 characters, not only white space. `snooze` is 6 characters,
written with no trailing newline, so the file is byte-for-byte the
word. The program also refuses to write anything that would fail
the gate and reads the file back to verify it before exiting.

The entry file is left at mode `0644`, so the collector — which
reads the outputs as a different user — can read it. The output
directory itself is never chmodded; it belongs to the harness.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # snooze
```

To point the output somewhere else (for a local check, for
example):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/owm-test python3 main.py
cat /tmp/owm-test/entry.txt   # snooze
```

## Files

| File | What it is |
| --- | --- |
| `main.py` | The entrypoint: writes the word to `entry.txt` in the output directory. |
| `README.md` | This file. |
| `LICENSE` | MIT license (SPDX: `MIT`). |
| `.makefun/owner.json` | The payout wallet that owns this entry. |

## License

MIT — see [LICENSE](LICENSE).

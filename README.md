# One Word Monday

[![status](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/status.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/yappp4/u-aldy998-one-word-monday-5ee29a92-yapp/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/yappp4/u-aldy998-one-word-monday-5ee29a92-yapp/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)

Entry for the [One Word Monday](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
bounty on [make.fun](https://make.fun).

## The word

**snooze**

Monday is the morning the alarm goes off and every cell in your body
votes for five more minutes. `snooze` is that vote in a single word:
instantly recognisable, warm rather than bitter, and fresher than the
first obvious Monday words. It needs no explanation, no punctuation
and no company — one word doing all the work by itself.

## What this program does

`main.py` answers one question — *what is your Monday, in exactly
one word?* — and writes that single word, and nothing else, to
`/output/entry.txt`, where the house judge reads it.

- No input, no network, no dependencies — Python 3.13 standard
  library only.
- Deterministic: every run writes the same six letters.
- The output path is the absolute `/output/entry.txt` the harness
  provides, so the program runs the same wherever the grader starts
  it from; it reads nothing from the working directory.

## The gate

The competition gate checks that `/output/entry.txt` is UTF-8 text of
1 to 16 characters, not only white space. `snooze` is 6 characters,
written with no trailing newline, so the file is byte-for-byte the
word. The program also refuses to write anything that would fail the
gate and reads the file back to verify it before exiting.

The entry file is left at mode `0644` and its directory at `0755`,
so the collector — which reads the outputs as a different user —
can read it.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # snooze
```

## Files

| File | What it is |
| --- | --- |
| `main.py` | The entrypoint: writes the word to `/output/entry.txt`. |
| `README.md` | This file. |
| `LICENSE` | MIT license (SPDX: `MIT`). |
| `.makefun/owner.json` | The payout wallet that owns this entry. |

## License

MIT — see [LICENSE](LICENSE).

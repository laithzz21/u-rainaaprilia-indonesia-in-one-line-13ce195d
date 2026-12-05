# Indonesia in One Line

[![make.fun](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/laithzz21/u-rainaaprilia-indonesia-in-one-line-13ce195d/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/laithzz21/u-rainaaprilia-indonesia-in-one-line-13ce195d/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)

## Entry

One vivid line promoting Indonesia — its food, sea, volcanoes, and people — written as plain text to `entry.txt`. The line is 254 characters including its trailing newline, within the 280-character cap used by `main.py`.

## What `main.py` does

`main.py` holds the one-line entry and validates that it is a single line with no internal newline, no control characters, no tabs or double spaces, and no surrounding whitespace, and that it stays within 280 characters including the trailing newline. It writes the entry plus one trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set; otherwise it uses `$MAKEFUN_OUTPUT` as a file or directory when set, then `/output/entry.txt` if `/output` exists, and otherwise `./output/entry.txt`. After writing, it reads the file back and asserts a byte-for-byte match before exiting successfully. It uses no network and writes no other files.

## How to run

```bash
python3 main.py
```

To choose the output directory explicitly:

```bash
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

## License

MIT License. See `LICENSE` for the full text.

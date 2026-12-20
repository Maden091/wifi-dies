# wifi-dies

One-sentence backup plan entry for the **Wi-Fi Dies** bounty on [make.fun](https://make.fun/).

## Entry

> I gently cup the router like a fainting pigeon and hum hold music.

Word count: **13 words** (within the required 12–14 word limit, single line).

## Output Contract

Running `main.py`:

1. Validates that the entry is a single line with 12 to 14 words.
2. Writes the exact line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (defaults to `/output/entry.txt`, creating the directory if needed).
3. Prints the exact same line to `stdout`.

## Usage

```bash
MAKEFUN_OUTPUT_DIR=/tmp/wifi-dies-out python3 main.py
cat /tmp/wifi-dies-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

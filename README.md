# Wi-Fi Dies, One Sentence: The Funny Backup Plan

A minimal Python submission for the make.fun bounty **Wi-Fi Dies, One Sentence: The Funny Backup Plan** (`u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8`).

## Behavior

Running `main.py` prints the one-sentence backup plan to stdout and writes the exact same line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt` if `MAKEFUN_OUTPUT_DIR` is unset).

## Usage

```bash
MAKEFUN_OUTPUT_DIR=/tmp/wifi-dies-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

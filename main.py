"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — make.fun entry."""

import os
import re
import sys
from pathlib import Path

ENTRY_LINE = (
    "When Wi-Fi dies, I finally introduce myself to the roommate eating my yogurt."
)
URL_PATTERN = re.compile(r"(?:https?://|www\.)", re.IGNORECASE)
WORD_TOKEN_PATTERN = re.compile(r"\w+")


def validate_entry(line: str) -> str:
    """Validate single-line format, length, URL exclusion, and word count."""
    if not line or line != line.strip():
        raise ValueError("Entry must not be empty or have leading/trailing whitespace.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("Entry must be a single line without control characters.")
    if "  " in line:
        raise ValueError("Entry must not contain consecutive spaces.")
    if len(line) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(line)}).")
    if URL_PATTERN.search(line):
        raise ValueError("Entry must not contain URLs.")
    word_count = len(line.split())
    if not (12 <= word_count <= 14):
        raise ValueError(f"Entry must be 12-14 words (got {word_count}).")
    token_count = len(WORD_TOKEN_PATTERN.findall(line))
    if not (12 <= token_count <= 14):
        raise ValueError(f"Entry must be 12-14 word tokens (got {token_count}).")
    return line


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR if set and non-empty, otherwise /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir) if env_dir else Path("/output")


def main() -> int:
    line = validate_entry(ENTRY_LINE)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    with out_file.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

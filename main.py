"""Print and save the one-sentence Wi-Fi outage backup plan entry."""

import os
from pathlib import Path

BACKUP_PLAN = "I gently cup the router like a fainting pigeon and hum hold music."
MIN_WORDS = 12
MAX_WORDS = 14


def validate_entry(text: str) -> str:
    """Validate that the entry is one clean sentence of 12 to 14 words."""
    line = text.strip()
    if not line:
        raise ValueError("Entry must not be empty.")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("Entry must be a single line without control whitespace.")
    if "  " in line:
        raise ValueError("Entry must not contain repeated spaces.")
    if line[-1] not in ".!?":
        raise ValueError("Entry must end with sentence punctuation.")
    word_count = len(line.split(" "))
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(
            f"Entry must be between {MIN_WORDS} and {MAX_WORDS} words, got {word_count}."
        )
    return line


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when non-empty, otherwise /output."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(target) if target else Path("/output")


def write_entry(output_dir: Path, line: str) -> Path:
    """Write the validated single-line entry to entry.txt in output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{line}\n", encoding="utf-8")
    return entry_path


def main() -> None:
    line = validate_entry(BACKUP_PLAN)
    write_entry(resolve_output_dir(), line)
    print(line)


if __name__ == "__main__":
    main()

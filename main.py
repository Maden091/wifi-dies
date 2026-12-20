"""Entrypoint for the 'Wi-Fi Dies, One Sentence: The Funny Backup Plan' bounty."""

import os
from pathlib import Path

BACKUP_PLAN = "I tape my phone to the ceiling fan to churn fresh Wi-Fi bars."


def validate_line(line: str) -> None:
    """Verify the entry is one single sentence of 12-14 words."""
    if "\n" in line or not line.strip():
        raise ValueError("Entry must be a single non-empty line.")
    words = line.split()
    if not (12 <= len(words) <= 14):
        raise ValueError(f"Expected 12-14 words, got {len(words)}.")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("Entry must be exactly one sentence ending with a period.")


def resolve_output_dir() -> Path:
    """Resolve $MAKEFUN_OUTPUT_DIR, falling back to /output when unset or blank."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def write_entry(line: str) -> Path:
    """Write the single-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output)."""
    validate_line(line)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{line}\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(BACKUP_PLAN)
    print(BACKUP_PLAN)


if __name__ == "__main__":
    main()

"""Print and save the one-sentence Wi-Fi backup plan entry."""

import os
from pathlib import Path

BACKUP_PLAN = "I bang on the wall until my unsuspecting neighbor finally reboots my internet."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(BACKUP_PLAN + "\n", encoding="utf-8")
    print(BACKUP_PLAN)


if __name__ == "__main__":
    main()

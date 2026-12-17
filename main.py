"""Write one confession from a Wi-Fi router to entry.txt."""

import os
from pathlib import Path

LINE = "I don't die every night, I just need ten minutes alone — you, 47 tabs, a smart fridge and a doorbell all ask me for directions at once."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

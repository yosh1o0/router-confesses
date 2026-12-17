"""Write one confession from a Wi-Fi router to entry.txt."""

import os
from pathlib import Path

LINE = "I don't die every night — I just reboot to escape your 47 open tabs and the fridge that won't stop gossiping."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

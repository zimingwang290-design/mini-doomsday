"""This program writes one line, a doomsday prediction, to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = "The apocalypse hits January 19, 2038, because the simulation ran on 32-bit Unix time and nobody budgeted for an upgrade."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dir_path = Path(output_dir)
    dir_path.mkdir(parents=True, exist_ok=True)
    file_path = dir_path / "entry.txt"
    file_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(file_path, 0o644)
    print(f"Wrote {len(ENTRY_TEXT)} characters.")


if __name__ == "__main__":
    main()

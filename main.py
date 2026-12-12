"""Entry for 'One Line for 2027: Bitcoin and AI'.

Writes a single line (167 characters, within the 200-character limit)
to /output/entry.txt, or to $OUTPUT_PATH when that env var is set.
"""

import os
from pathlib import Path

LINE = "By December 2027, AI agents will sign more Bitcoin transactions than humans do — mostly tiny ones, paying each other for data while their owners argue about the price."

def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} characters, over the 200 limit"
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

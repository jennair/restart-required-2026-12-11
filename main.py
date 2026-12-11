"""Entry for 'Restart Required to Update: The Honest One-Line Popup'.

Writes the approved one-line popup text to entry.txt in OUTPUT_DIR.
The line is 168 characters long.
"""

import os
from pathlib import Path

TEXT = "Restart required. I waited for the last 10 minutes before your thesis deadline \u2014 11,400 words, unsaved since 2 a.m., supervisor waiting. The update? A darker dark mode."

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()

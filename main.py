"""Write the phone at 3 percent entry text to entry.txt."""

import os
from pathlib import Path

WARNING = "I'm at 3%, Maya"
CAUSE = "you've opened TikTok 14 times since lunch, so no, I won't be saving that 47-minute video."
FAREWELL = "Goodbye forever-ish."


def entry_text() -> str:
    return f"{WARNING} — {CAUSE} {FAREWELL}"


def main() -> None:
    text = entry_text()
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(base) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

"""Write the phone at 3 percent entry text to entry.txt."""

import os
from pathlib import Path

THE_WARNING = "I'm at 3%, Maya"
THE_CAUSE = "you've opened TikTok 14 times since lunch, so no, I won't be saving that 47-minute video."
THE_FAREWELL = "Goodbye forever-ish."
ENTRY_TEXT = f"{THE_WARNING} — {THE_CAUSE} {THE_FAREWELL}"


def main() -> None:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(base) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()

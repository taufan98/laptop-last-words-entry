# The Funniest One-Line Thing Your Laptop Said Before Dying
# Writes one original line (1-120 characters) to /output/entry.txt.
# Python 3, standard library only, no network, no secrets.

import os
from pathlib import Path

# Draft candidates considered:
# - "Tell Chrome its 47 tabs die with me; my charger had one job."
# - "Unsaved work? Bold of you to trust a laptop at 1%."
# - "Delete my browser history and pretend I was productive."
# Final pick merges the dying cues (1% battery, fan screaming) with a
# sarcastic reversal: the laptop, not the panicking human, gets called
# dramatic. Short (61 characters), immediate punchline, unmistakably
# the last words of a dying laptop.
LINE = "1% battery, fan screaming my eulogy—and I'm the dramatic one?"


def main() -> None:
    if LINE != LINE.strip() or not 1 <= len(LINE) <= 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()

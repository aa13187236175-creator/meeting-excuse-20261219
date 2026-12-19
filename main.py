"""Funniest excuse for missing a meeting: one sentence, at most 20 words."""
import os
from pathlib import Path

LINE = (
    "Sorry I missed it — I was so focused on preparing for the meeting "
    "that I forgot to attend it."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert len(LINE.split()) <= 20, len(LINE.split())
    assert 1 <= len(LINE) <= 150, len(LINE)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

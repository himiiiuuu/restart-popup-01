#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest popup line (187 chars, <= 199) to
/output/entry.txt.
"""
import os

LINE = (
    "Restart required. This update only changes the logo. "
    "Your 40 unsaved tabs, including the resignation letter "
    "you haven't sent, will close forever. "
    "[Restart now] [Pretend I didn't see this]"
)


def main():
    assert 1 <= len(LINE) <= 199, "line must be 1-199 chars, got %d" % len(LINE)
    assert LINE.strip() == LINE, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

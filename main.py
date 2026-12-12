#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes the brutally honest restart popup line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
"""
import os

ENTRY = (
    "Restart required. We waited until your upload hit 99%, your draft was "
    "perfect, and your meeting starts in 4 minutes. It fixes a typo in a "
    "menu you've never opened. [Restart now] [Later, louder]"
)


def validate_entry(text):
    """Enforce the competition gate before writing: the entry must be
    UTF-8 text of 1 to 199 characters, not only white space, one line.
    Raises SystemExit with the reason instead of writing a bad entry."""
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry is not valid UTF-8 text: {exc}")
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-199")
    if "\n" in text.strip() or "\r" in text.strip():
        raise SystemExit("entry must be a single line")
    return text


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

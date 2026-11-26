#!/usr/bin/env python3
"""One Line, One Laugh: write one funny line to /output/entry.txt.

Stdlib only. No network, no input files, nothing to install.
"""

from pathlib import Path

ENTRY = "My smoke detector goes off every time I cook, so at least one thing in this house believes in me."

OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Keep the gate happy: one line, 1-140 characters, not blank."""
    line = text.strip()
    if not line:
        raise SystemExit("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(line)}")
    return line


def main() -> None:
    text = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT}")


if __name__ == "__main__":
    main()

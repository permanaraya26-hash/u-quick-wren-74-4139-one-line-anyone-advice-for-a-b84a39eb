"""One line of advice for someone starting over.

Writes a single advice line to /output/entry.txt.
The line is a fixed, original sentence: deterministic output, no I/O
beyond the single write. Before writing, the program checks the line
against the competition gate itself (UTF-8, 1-120 characters, one line,
not only whitespace) and refuses to write an invalid entry.
"""

import os

LINE = (
    "Don't rebuild your whole life today \u2014 "
    "just make your bed, open the window, and let that be enough."
)


def validate(line: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing junk."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

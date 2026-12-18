"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

Writes the line to /output/entry.txt when that directory is writable,
and always prints it so a local run shows exactly what was entered.
"""

from pathlib import Path

# The pillow takes the stand: it did not trap its owner in bed, it was
# negotiating with the alarm clock, and the owner paid up willingly.
LINE = (
    "I didn't keep you in bed, Your Honor; I was negotiating with your "
    "alarm, and you happily paid the ransom: five more minutes."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must be a single line with no control characters")
    if len(line) > 160:
        raise ValueError(f"line is {len(line)} characters, over the 160 limit")
    line.encode("utf-8")  # must be encodable as UTF-8 text
    return line


def main() -> None:
    line = validate(LINE)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line, encoding="utf-8")
    except OSError:
        # Local runs may have no writable /output; printing still works.
        pass
    print(line)


if __name__ == "__main__":
    main()

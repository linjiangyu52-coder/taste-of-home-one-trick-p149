"""Taste of Home: One Line, One Trick entry.

Gate: the submission must be UTF-8 text, a single line of 1-200
characters, written to /output/entry.txt (falling back to ./entry.txt
when /output does not exist, e.g. for local runs). This program
validates the line against that gate before writing it, so an empty,
multi-line, or over-long entry fails loudly instead of being shipped.
"""

from pathlib import Path

LINE = "Mum's pork-and-chive dumplings: she beats ice-cold ginger water into the filling, spoon by spoon, until it just holds — so the first bite bursts, juicy enough to scald whoever wouldn't wait."


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters; limit is 200")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path("/output") if Path("/output").is_dir() else Path(".")
    output_path = output_dir / "entry.txt"
    output_path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()

"""Taste of Home: One Line, One Trick entry.

The competition gate wants UTF-8 text of 1 to 200 characters at
/output/entry.txt. This program writes exactly one home recipe line
there, falling back to ./entry.txt for a local check when /output is
not present, and refuses to write anything that would fail the gate.
"""

from pathlib import Path

# One dish, one trick: ice-cold ginger water beaten into the filling
# is what makes these dumplings burst instead of merely steaming.
LINE = (
    "Mum's pork-and-chive dumplings: she beats ice-cold ginger water "
    "into the filling, spoon by spoon, until it just holds — so the "
    "first bite bursts, juicy enough to scald whoever wouldn't wait."
)

MAX_CHARS = 200


def check(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def output_path() -> Path:
    harness_dir = Path("/output")
    return harness_dir / "entry.txt" if harness_dir.is_dir() else Path("entry.txt")


def main() -> None:
    line = check(LINE)
    path = output_path()
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"{len(line)} characters -> {path}")


if __name__ == "__main__":
    main()

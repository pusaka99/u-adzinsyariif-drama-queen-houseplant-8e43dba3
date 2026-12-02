"""Drama Queen Houseplant: one dramatic line from an unwatered plant.

The program writes a single line of text to /output/entry.txt.
The line is fixed and deterministic, so every run produces the
exact same bytes.
"""

from pathlib import Path

LINE = (
    "Day nine without water. I have started writing my will "
    "in fallen leaves, and you are not in it."
)


def main() -> None:
    # The sealed gate accepts 1 to 140 UTF-8 characters; refuse to
    # write anything outside it rather than submit an invalid line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

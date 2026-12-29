"""One-Line Recipe for the Perfect Pancakes.

The whole method in one breath: lumpy batter, a short rest,
one flip when the bubbles stay open, syrup to finish.
"""

from pathlib import Path

ENTRY = (
    "Whisk lumpy batter, rest it ten minutes, then flip once when "
    "the bubbles pop and stay open — golden outside, cloud inside, "
    "syrup doing the rest."
)
MAX_CHARS = 160


def check(entry: str) -> None:
    # A recipe you can read off the pan: one line, no spillover.
    if "\n" in entry or entry != entry.strip():
        raise ValueError("one clean line only")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry out of range")


def main() -> None:
    check(ENTRY)
    for target in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()

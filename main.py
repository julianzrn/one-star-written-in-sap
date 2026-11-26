"""Entry for make.fun competition: u-steady-puffin-78-1922-one-star-written-in-sap-2ea1f4f4.

Running this program writes the entry line to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

RATING = "One star. I am a succulent — my whole deal is needing almost nothing — "
VERDICT = "and he still found my minimum and went under it."

ENTRY = RATING + VERDICT


def write_entry(text: str, path: Path) -> None:
    """Write *text* to *path* as UTF-8, with no trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    """Write the entry line to the fixed output path."""
    write_entry(ENTRY, OUTPUT_PATH)


if __name__ == "__main__":
    main()

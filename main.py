"""Write the one-line entry for the 3 a.m. refactor commit message bounty."""

from pathlib import Path

ENTRY = "Inline the config loader; the abstraction was a for-loop in a trench coat, and the trench coat had three meetings."


def candidate_targets() -> list[Path]:
    """Preferred absolute output first, relative fallback second."""
    return [Path("/output/entry.txt"), Path("output/entry.txt")]


def write_entry(target: Path) -> None:
    """Create the parent directory and write the entry line to target."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    last_error = None
    for target in candidate_targets():
        try:
            write_entry(target)
            print(ENTRY)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()

"""A tiny 3 a.m. confession, delivered as one honest commit line.

The joke lives in the gap between grand architecture language and the
small loop hiding underneath it. This module simply preserves that line
exactly, writes it where the bounty expects output, and echoes it back
so a human running the file sees the punchline immediately.
"""

from pathlib import Path


# The whole entry. One line, no decoration, no escape hatch.
ENTRY_LINE = (
    "Inline the config loader; the abstraction was a for-loop "
    "in a trench coat, and the trench coat had three meetings."
)


def choose_destination() -> Path:
    """Prefer the absolute output mount, with a local fallback.

    Some runners provide /output as the collection point. When that
    location is not writable, a relative output folder keeps the same
    behaviour available for a plain local run.
    """
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        # A parent that exists is not enough on its own; the write in
        # main() is the real test, so this helper stays optimistic.
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def sanity_check(line: str) -> str:
    """Guard the one-line promise before anything touches disk.

    A commit-message entry earns its keep by staying a single line.
    Reject empty text and embedded newlines early, then hand back the
    stripped line so callers write exactly what was checked.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry line must stay on one line")
    return cleaned


def write_entry(destination: Path, line: str) -> None:
    """Write the line plus a trailing newline, creating parents first."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    """Write the entry, fall back if needed, and print the line."""
    checked_line = sanity_check(ENTRY_LINE)
    destination = choose_destination()
    try:
        write_entry(destination, checked_line)
    except OSError:
        # The absolute path looked plausible but refused the write.
        # Keep the promise anyway by using the local output folder.
        fallback = Path("output/entry.txt")
        write_entry(fallback, checked_line)
    print(checked_line)


if __name__ == "__main__":
    main()

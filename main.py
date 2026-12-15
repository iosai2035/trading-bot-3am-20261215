#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line to the entry output file.

The competition gate is a single UTF-8 text line of 1-140 characters.
The line is kept as one constant so the shipped text is deterministic
and can be checked exactly by the tests.
"""

from pathlib import Path

# Final line, scored against the brief: an alert-shaped opening a
# half-asleep human can scan, a concrete losing long position, the
# bot's own first-person averaging-down confession (it has clearly
# been awake with this position all night), then misdirected
# optimism with the funniest word held to the very end.
STATUS_LINE = (
    "03:00 status: Still long, down 31%. "
    "I averaged down twice — good news, we now need a much smaller miracle."
)

MAX_LENGTH = 140


def output_path() -> Path:
    """Return /output/entry.txt, falling back to ./entry.txt locally."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        # Probe writability without truncating a previous entry yet.
        probe = preferred.parent / ".entry-write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return preferred
    except OSError:
        return Path("entry.txt")


def validate_line(line: str) -> str:
    """Return the stripped line, or raise if it breaks the gate."""
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= MAX_LENGTH:
        raise ValueError(f"status line must be 1-{MAX_LENGTH} characters")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("status line must be a single line")
    # Fail loudly here rather than writing bytes a UTF-8 reader
    # would reject at judging time.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def main() -> None:
    line = validate_line(STATUS_LINE)
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

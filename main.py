"""Write the honest restart-required popup line to entry.txt.

Deterministic, offline, standard library only. The deliverable is one
plain-text line of at most 199 characters: the popup confesses it stayed
quiet through lunch and chose the worst possible second to appear, then
offers the honest fake choice every such popup really gives you.
"""

from pathlib import Path

LINE = (
    "Restart required: I stayed quiet all lunch, then chose the second "
    "your 40th tab was an expiring checkout, your doc said Unsaved, and "
    "the OTP hit 0:19. [Restart now] [Also restart now]"
)


assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"


def write_entry() -> Path:
    """Write LINE to /output/entry.txt, falling back to ./output/entry.txt."""
    for directory in (Path("/output"), Path("output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()

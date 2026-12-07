"""Entry for make.fun's "Your Cat's Name and Why It's Called That: One Line"
bounty (program/v1 harness).

The program prints one line of plain text and saves it to
/output/entry.txt: the cat's name, and why it is called that. One idea,
one turn — the name is the crime scene. Biscuit earned hers by moving
into the biscuit tin on day one, and only cheese got her out. Fixed text,
no randomness, no network, no input files: every run writes the same
129 bytes.
"""

# Champion-standard check, measured 2026-12-07 by running this file:
# one line, 129 bytes — inside the winners' 67-252 B range and the
# rank-1 band 106-198 B. One idea (the name), one turn (only cheese
# got her out), one concrete detail set named once.

from pathlib import Path

ENTRY = "My cat is Biscuit because on day one she climbed into the biscuit tin, curled up on the digestives, and only came out for cheese."

MAX_CHARS = 280
OUT_DIR = Path("/output")
FALLBACK_DIR = Path("output")


def write_entry() -> Path:
    """Write ENTRY to /output/entry.txt, falling back to output/entry.txt."""
    try:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        target = OUT_DIR / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        FALLBACK_DIR.mkdir(parents=True, exist_ok=True)
        target = FALLBACK_DIR / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    return target


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}")
    if "\n" in ENTRY:
        raise ValueError("entry must be one line")
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()

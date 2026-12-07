"""Your Cat's Name and Why It's Called That: One Line — make.fun entry.

A program in the program/v1 harness pattern: it writes one line of plain
text to /output/entry.txt — the cat's name, and why it is called that.
One idea, one turn: the name is the crime scene — Biscuit earned her name
by moving into the biscuit tin on day one, and only cheese got her out.
129 bytes. The output is fixed text: no randomness, no network, no input
files, so two runs produce the same file.
"""

# Champion-standard check (2026-12-07, measured by running main.py):
# artifact = 129 bytes, 1 line, inside the winners' 67-252 B range and
# the rank-1 band 106-198 B. One idea (the name), one turn (only cheese
# got her out), one concrete detail set named once.

import os

ENTRY = "My cat is Biscuit because on day one she climbed into the biscuit tin, curled up on the digestives, and only came out for cheese."

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local run without a writable /output: mirror it next to the program.
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

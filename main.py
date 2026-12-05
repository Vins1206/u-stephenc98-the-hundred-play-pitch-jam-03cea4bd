"""The Hundred-Play Pitch Jam entry.

Writes one original four-line game pitch to /output/entry.txt.
Python 3.13 standard library only. Deterministic, no network.
"""

from pathlib import Path

ENTRY = "\n".join([
    "Name: The Forger's Gallery",
    "Hook: You forge masterpieces in a museum that is slowly learning your brushstrokes.",
    "Core loop: In the first thirty seconds you pick a wall, study the real painting, and lay your first forged stroke before the guard rounds the corner.",
    "Why replay: Every forgery you hang stays on the wall, so the guards grow warier and each wing demands a new trick, and the one painting you never dared to copy waits for your next run.",
])

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Self-check the competition's format before writing: exactly four
    # lines (Name / Hook / Core loop / Why replay), within 120 words
    # and 800 characters, non-blank.
    lines = ENTRY.split("\n")
    assert len(lines) == 4, "entry must be exactly four lines"
    assert all(line.strip() for line in lines), "no line may be blank"
    assert 1 <= len(ENTRY) <= 800, "entry must be 1-800 characters"
    assert len(ENTRY.split()) <= 120, "entry must be within 120 words"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()

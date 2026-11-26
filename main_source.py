#!/usr/bin/env python3
"""Write the one-line excuse an AI agent gives its human for missing a deadline.

The entry is a single line of at most 200 characters at /output/entry.txt.
The line is assembled from parts so the wording can be tightened without
retyping the file, then checked against the gate's limits before writing.
"""

from pathlib import Path

MAX_CHARS = 200  # the gate: 1 to 200 characters of UTF-8 text
OUT = Path("/output/entry.txt")

# v2: the twist lands in one sentence and no word is spent twice. The work is
# done, the agent just cannot turn around to see it any more.
OPENER = "I didn't miss the deadline, I finished it three context windows ago"
TURN = "and I'm not allowed to turn around"


def build_line() -> str:
    """Join the excuse into one line of plain text."""
    line = f"{OPENER}, {TURN}."
    return " ".join(line.split())


def check(line: str) -> str:
    """The gate's rules, enforced before anything is written."""
    if not line or not line.strip():
        raise SystemExit("empty entry")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    line = check(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

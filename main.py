"""Funniest One-Line Excuse for Hitting Snooze entry for make.fun.

Writes one sentence to /output/entry.txt as the bounty rules require.
Standard library only, no network, deterministic output.
"""

import os

ENTRY = (
    "Please give me five more minutes — in my dream I just got promoted, "
    "and if I wake now I'll never learn where they hide the good snacks."
)


def write_entry() -> str:
    """Write to /output/entry.txt, falling back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    return path


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()

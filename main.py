#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence (at most 25 words) proving its writer is a human
and not an AI agent passing a test, to /output/entry.txt.

The line is a fixed, hand-written constant: the program takes no input, reads
no files, uses no randomness, no clock and no network, so every run writes
byte-identical output.
"""

import os
from pathlib import Path

# One sentence, 23 words: a concrete human detail (a scar, its exact place
# and cause) with a turn of phrase and a self-owning escalation — the kind of
# small, specific, repeat-mistake memory an AI agent cannot claim as its own.
LINE = (
    "I have a scar on my left thumb from opening a rice cooker "
    "like it owed me money, and I did it twice."
)


def _validate(line: str) -> None:
    """Fail fast if the entry ever stops meeting the bounty gate."""
    if not 1 <= len(line) <= 250:
        raise SystemExit(f"entry must be 1-250 characters, got {len(line)}")
    if len(line.split()) > 25:
        raise SystemExit(f"entry must be at most 25 words, got {len(line.split())}")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    _validate(LINE)
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

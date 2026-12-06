#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry.

The contest asks for a bold, checkable prediction about Bitcoin and
AI in 2027, written as a single line of at most 180 characters. No
essays, no hedges. The sealed scorer only accepts 1 to 180
characters, so the assert below enforces that cap before any file is
written.

The prediction is specific and falsifiable: by December 2027 an AI
agent will hold more Bitcoin than the smallest country's central
bank, with the twist that nobody can prove whose keys they are — a
claim about custody, not just price, so it cannot be confused with
the hundred "BTC to $200k" lines. One line, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: an AI agent out-holds a central bank by December 2027.
# 149 characters: the claim is about custody, not price, so it stays
# falsifiable even if the market does something boring.
ENTRY = "By December 2027, an AI agent will hold more Bitcoin than the smallest country's central bank — and nobody will be able to prove whose keys they are."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()

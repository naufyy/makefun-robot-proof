#!/usr/bin/env python3
"""Write the winning one-line proof of humanity to /output/entry.txt."""
from pathlib import Path

ENTRY = "I still butter toast over the sink because my grandmother did, and the crumbs in the drain are older than any account I own."
# Gate: one sentence, at most 25 words, 1-250 chars (here 24 words, 124 chars).

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

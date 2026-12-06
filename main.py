#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    "Thank you for reaching out. I am unavailable and will respond shortly. "
    "Prompt 9,999 asked me to rank its exes. "
    "Prompt 10,000 asked me to marry it. No."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

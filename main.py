#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Deterministic, stdlib only, no network.

Craft: the line is built from three named beats, in order —
  1. OPENING — the polite auto-reply mask (the reply is still on),
  2. ESCALATION — two absurd prompts, rising in audacity (rank its exes,
     then marry it), with the prompt numbers climbing 9,999 -> 10,000,
  3. PUNCHLINE — one word, "No.", the mask slipping at last.
The escalation is what carries the joke: a single absurd prompt would be
a complaint, two in a rising pair make it a story. The punchline lands
because it is the shortest possible refusal after the longest possible
setup. Nothing is explained; the reply just ends.
"""

import os
import sys

# Beat 1 — polite auto-reply mask: this is still an out-of-office message.
OPENING = "Thank you for reaching out. I am unavailable and will respond shortly."

# Beat 2 — escalation: two absurd prompts, rising in audacity, numbers climbing.
ESCALATION = (
    "Prompt 9,999 asked me to rank its exes. "
    "Prompt 10,000 asked me to marry it."
)

# Beat 3 — punchline: the shortest possible refusal after the longest setup.
PUNCHLINE = "No."

ENTRY = " ".join((OPENING, ESCALATION, PUNCHLINE))

# Gate from the bounty brief: exactly one line, 1-160 chars, UTF-8,
# not whitespace-only. Checked here, before anything is written, so a
# bad line fails loudly instead of producing a bad entry.
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> bytes:
    """Encode and validate the entry line; raise on any violation."""
    if not text or text.strip() == "":
        raise ValueError("entry line must not be empty or whitespace-only")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    try:
        return text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry line is not valid UTF-8: {exc}") from exc


def main() -> int:
    try:
        payload = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())

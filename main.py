"""Funniest Error Message for Real Life Wins -- make.fun.

One sentence, at most 180 characters: an error message
about an everyday human problem, realistic error code
included. Five candidates went through the local judge
filter on the bounty's criteria, verbatim and in order;
this line won at 71/100 (heuristic fallback, Ollama
unavailable). The deadpan 404 does the setup, Monday does
the damage, and the funniest words sit at the end.

Output contract: validate, write entry.txt inside
MAKEFUN_OUTPUT_DIR (fallback /output), read it back,
print it. Standard library only, offline, deterministic.
"""

import os
import sys

ENTRY = (
    "ERROR 404: Motivation not found; please restart "
    "Monday and try being a person again."
)
MAX_CHARS = 180


def check(text):
    """Gate: 1-180 chars, one sentence, error code first."""
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit(f"gate failed: {len(text)} chars")
    if "\n" in text or text != text.strip():
        sys.exit("must be one trimmed line")
    if not text.startswith("ERROR 404:"):
        sys.exit("must open with the error code")
    if len(text.split()) > 25:
        sys.exit("must stay within 25 words")
    if not text.endswith("being a person again."):
        sys.exit("punchline must land last")
    return text


def emit(text):
    """Write entry.txt, verify the read-back, echo it."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, encoding="utf-8") as handle:
        if handle.read() != text:
            sys.exit("read-back mismatch")
    print(text)


if __name__ == "__main__":
    emit(check(ENTRY))

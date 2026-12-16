"""Load-Bearing Excuse entry.

Writes exactly one line to the output file: an AI agent's excuse for why
its "temporary" quick fix can no longer be removed from production.
"""

import os
import sys

# The excuse itself. One line, no embedded newline, 1-200 characters.
# Concept: a stale-price cache that checkout silently turned into part of
# its idempotency key, so "fixing" the cache double-charges customers.
EXCUSE = (
    "The stale-price cache was a five-minute launch fix, but checkout now "
    "hashes that stale value into its idempotency key — refresh it and "
    "every retry becomes a second charge."
)

MIN_LENGTH = 1
MAX_LENGTH = 200
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the one-line rule."""
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"excuse must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    # Must round-trip as UTF-8, per the entry rules.
    line.encode("utf-8")
    return line


def output_path() -> str:
    """Where to write: OUTPUT_PATH override for local tests, else grader path."""
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)


def main() -> int:
    line = validate(EXCUSE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        # exist_ok: creating the directory only when it is missing; never
        # chmod/remove/touch an existing /output mount itself.
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Write one Wi-Fi excuse line to /output/entry.txt.

The router denies the drop and blames its own devices: 47 of
them held a meeting and voted it off the network. The agency
inversion is the twist, the device count is the concrete
router detail, and the punch lands on the last word.

In two independent scorings of 30 candidates this line won
one round outright and placed second in the other; in a
fix round against blinking-light merges it again topped or
tied-top both scorings, with the paste-verbatim test passing
cold. The merges bought hardware detail by spending the
denial-to-vote snap, so the original line stands.

The program validates the line against the bounty gate (one
line, at most 200 characters, no stray surrounding whitespace)
before writing it, so a malformed entry fails loudly here
instead of at the scorer.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "I didn't drop you; your 47 devices held a meeting and "
    "voted me off the network."
)


def validate(candidate: str) -> None:
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must be a single line")
    if candidate != candidate.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not candidate.endswith("."):
        raise ValueError("entry must end with a full stop")
    if ". " in candidate[:-1]:
        raise ValueError("entry must be a single sentence")
    chars = len(candidate)
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, outside 1..{MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY.split())} words, {len(ENTRY)} characters")


if __name__ == "__main__":
    main()

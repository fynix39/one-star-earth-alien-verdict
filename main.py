"""One-Star Earth: An Alien's Verdict (make.fun entry).

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt. Deterministic: no network, no
randomness, no clock. Python 3.13 standard library only.
"""

import re
from pathlib import Path

TEXT = (
    "The shuttle from the spaceport took three hours to cover eleven "
    "kilometres, most of it stationary. One star, would not return."
)

OUTPUT_PATH = Path("/output/entry.txt")


def sentence_count(text: str) -> int:
    """Count sentences by terminal punctuation followed by space/end."""
    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not (1 <= len(text) <= 250):
        raise ValueError(f"text must be 1-250 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("text must not be whitespace-only")
    if sentence_count(text) > 2:
        raise ValueError(f"text must be at most 2 sentences, got {sentence_count(text)}")


def main() -> None:
    validate(TEXT)
    data = TEXT.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    read_back = OUTPUT_PATH.read_bytes()
    if read_back != data:
        raise ValueError("read-back differs from written bytes")
    print(f"wrote {len(data)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

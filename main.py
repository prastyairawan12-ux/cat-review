#!/usr/bin/env python3
"""One-star review, written by the cat.

Bounty: One-Star Review, Written by the Cat
(u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

The entry is a single one-star review in the voice of a cat who is
unimpressed with the household: feeding times are late, the laptop
(the cat's favourite warm spot) is occupied, and the cat is still
not the boss. The program writes that review verbatim to
/output/entry.txt and then verifies the file on disk byte for byte,
so a truncated write, a wrong encoding, or a stray newline can never
slip through unnoticed.
"""

import hashlib
from pathlib import Path

ENTRY = "One star. Feeding times are late, the laptop is warm, and I am still not the boss here."
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 130


def check_gate(text: str) -> None:
    """Fail with a specific message if the text breaks the bounty gate.

    The gate is 1-130 characters, counted in characters (not bytes),
    and the text must contain something other than white space.
    """
    if not text.strip():
        raise SystemExit("gate failed: entry is empty or only white space")
    n_chars = len(text)
    if n_chars < MIN_CHARS:
        raise SystemExit(
            f"gate failed: entry is {n_chars} chars, below the minimum "
            f"of {MIN_CHARS} chars"
        )
    if n_chars > MAX_CHARS:
        raise SystemExit(
            f"gate failed: entry is {n_chars} chars, above the maximum "
            f"of {MAX_CHARS} chars"
        )


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    check_gate(ENTRY)

    expected_bytes = ENTRY.encode("utf-8")
    expected_sha256 = sha256_hex(expected_bytes)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(expected_bytes)

    # Verify after write: read the raw bytes back and compare exactly.
    # Checking bytes (not just str) catches encoding changes, a stray
    # trailing newline, and partial writes alike.
    written_bytes = OUTPUT_PATH.read_bytes()
    if written_bytes != expected_bytes:
        raise SystemExit(
            "verification failed: /output/entry.txt bytes differ from the "
            f"expected text (wrote {len(written_bytes)} bytes, expected "
            f"{len(expected_bytes)} bytes)"
        )
    written_text = written_bytes.decode("utf-8")
    if written_text != ENTRY:
        raise SystemExit(
            "verification failed: /output/entry.txt decoded text does not "
            "match the expected entry"
        )
    written_sha256 = sha256_hex(written_bytes)
    if written_sha256 != expected_sha256:
        raise SystemExit(
            "verification failed: sha256 mismatch for /output/entry.txt "
            f"(got {written_sha256}, expected {expected_sha256})"
        )

    print(
        f"wrote {OUTPUT_PATH} "
        f"({len(ENTRY)} chars, {len(expected_bytes)} bytes, "
        f"sha256 {expected_sha256})"
    )


if __name__ == "__main__":
    main()

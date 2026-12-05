#!/usr/bin/env python3
"""Nightshift Tagline Contest entry.

Writes one tagline to /output/entry.txt: the line chosen in candidates.md
after scoring 8 candidates against every criterion of the judge rubric.

Chosen line (11 words, 89 chars, no trailing newline):
    Nightshift: the real x402 agent-payments economy, measured on-chain, corrected in public.

Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os

TAGLINE = (
    "Nightshift: the real x402 agent-payments economy, "
    "measured on-chain, corrected in public."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to 100
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(TAGLINE) <= 100, len(TAGLINE)
    assert TAGLINE.strip(), "tagline must not be only white space"
    assert len(TAGLINE.split()) < 15, "tagline must be under fifteen words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()

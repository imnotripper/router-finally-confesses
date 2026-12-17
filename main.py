#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Wi-Fi Router Finally Confesses — make.fun entry.

Writes one line (1-280 characters): the router's deadpan confession
of why it dies at the worst moment every night.
Standard library only.
"""

import os
from pathlib import Path

# Winner of an 8-candidate blind order-swapped duel, margin >= 2
# (see CANDIDATES.md): the 2019 SSID
# grudge is specific and absurd, delivered deadpan in two seconds,
# and "buffering is my revenge" is the clean punchline.
ENTRY = (
    "I die at the finale on purpose: you named me PrettyFlyForAWiFi "
    "in 2019, never thanked me once, and buffering is my revenge."
)
MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the gate: one short confession line."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate violated: {len(text)} chars")
    if "buffering" not in text or "finale" not in text:
        raise ValueError("confession must own the worst moment")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != ENTRY:
        raise RuntimeError("round-trip mismatch")
    print(ENTRY)
    print(f"({len(ENTRY)} chars) -> {target}")


if __name__ == "__main__":
    main()

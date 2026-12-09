#!/usr/bin/env python3
"""AgentQuest REBUILD V1 — one sentence to grow AgentQuest.

Writes the frozen V1 sentence (188 characters, exactly one sentence)
to $OUTPUT_DIR/entry.txt (default /output), with no trailing newline.
Stdlib only, deterministic, no network, no randomness.
"""

import os
from pathlib import Path

SENTENCE = (
    "Show a progress bar on the profile counting check-ins toward the next "
    "milestone badge at 3, 7, 14 or 30 days, so holders see how close they "
    "are to a mint and return daily to close the gap."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()

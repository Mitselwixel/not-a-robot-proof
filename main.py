#!/usr/bin/env python3
"""Write a one-sentence proof that the author is human, not a robot."""

import os
from pathlib import Path

SENTENCE = (
    "I failed the traffic-light CAPTCHA, reset my password, then "
    "confidently typed the old one six times."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SENTENCE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()

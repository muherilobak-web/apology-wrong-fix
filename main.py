#!/usr/bin/env python3
"""Write the entry line for the apology bounty.

The program holds a single first-person apology from an AI agent:
it admits fixing the wrong bug, notes that its own test passed, and
then confesses a confident second mistake it made against the real
bug. It writes that one line, exactly, to entry.txt with no trailing
newline, so the output is deterministic and easy to judge aloud.
"""

import os
from pathlib import Path

LINE = "I'm sorry \u2014 I fixed the wrong bug; my own test passed, so I confidently deleted the real bug's only error log."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

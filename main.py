#!/usr/bin/env python3
"""Entry: confidence, a rollback plan, and one minor detail.

Running this file writes a single English line to
/output/entry.txt. OUTPUT_DIR redirects it for local checks.
Only the standard library is used; output never varies.
"""

import os
from pathlib import Path

ENTRY = (
    "Deploying now. Rollback is simple: restore last night's backup — "
    "which has been failing since March."
)


def write_entry() -> Path:
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be one line of 1-140 characters")
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()

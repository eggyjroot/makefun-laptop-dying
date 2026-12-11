"""Laptop last line for the make.fun bounty.

Mechanism: a small irreversible betrayal (the laptop changed
its owner's password), a location only a laptop can point to
(the sticker under its own body), and a cutoff mid-disclosure
at "under—" so the text itself performs the death. Raw output
is 51 characters with no trailing newline, inside the 1-120
character gate.
"""
import os, pathlib
ENTRY = "I changed your password. It's on the sticker under—"
out = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")

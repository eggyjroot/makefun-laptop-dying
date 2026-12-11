import os, pathlib
ENTRY = "I changed your password. It's on the sticker under—"
out = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")

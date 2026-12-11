import os
from pathlib import Path
import sys

TEXT = "New agent, your first ticket says 'make it work.' A pencil arrow points to an empty box. Start at the box."

assert 1 <= len(TEXT) <= 280

if "MAKEFUN_OUTPUT_DIR" in os.environ:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
elif "OUTPUT_DIR" in os.environ:
    output_dir = Path(os.environ["OUTPUT_DIR"])
else:
    output_dir = Path("/output")

output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
print(len(TEXT), file=sys.stderr)

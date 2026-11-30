import json
import os
from pathlib import Path

TAG = "agent-excuse-desk"
TOP = 240
STAMP = "r422aex"

raw = Path(Path(__file__).resolve().parent, "entry.txt").read_text(encoding="utf-8")
core = raw.strip()
bed = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
bed.mkdir(parents=True, exist_ok=True)
bed.joinpath("entry.txt").write_text(core, encoding="utf-8")
ok = 0 < len(core) <= TOP
print(json.dumps({"ok": ok, "tag": TAG, "chars": len(core), "top": TOP, "stamp": STAMP}))

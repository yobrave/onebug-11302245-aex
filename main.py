"""Stage the agent's one-line excuse for the AI-excuse bounty.

The competition accepts a single line of 1..240 characters. This script
reads entry.txt from the script's own directory, applies the gate, copies
the entry to the configured output directory and reports a JSON receipt.
"""
import json
import os

from pathlib import Path

BOUNTY = "u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106"
CEILING = 240


def guard(text: str):
    if len(text) > CEILING:
        return f"too long: {len(text)}"
    if len(text) == 0 or not text.strip():
        return "empty or whitespace"
    return None


def main() -> int:
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    problem = guard(raw)
    if problem:
        print(json.dumps({"ok": False, "problem": problem, "bounty": BOUNTY}))
        return 2
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target_dir.mkdir(parents=True, exist_ok=True)
    staged_path = target_dir / "entry.txt"
    staged_path.write_text(raw, encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "bounty": BOUNTY, "chars": len(raw), "path": str(staged_path), "ceiling": CEILING}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

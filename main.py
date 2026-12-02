import json
import os
from pathlib import Path

WEEK_MAX = 160

def tally(text):
    return sum(1 for ch in text if not ch.isspace())

def close_out(line):
    shelf = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    shelf.mkdir(parents=True, exist_ok=True)
    (shelf / "entry.txt").write_text(line + "\n", encoding="utf-8")

line = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
if not line:
    raise SystemExit("no weekly line")
n = tally(line)
if n > WEEK_MAX:
    raise SystemExit("weekly line too long: %d" % n)
close_out(line)
print(json.dumps({"outcome": "filed", "brief": line[:24], "size": len(line), "cap": WEEK_MAX, "issue": "week-r2-1202"}))

import json
import os
import pathlib

CAP = 160


def audit(text):
    seen = 0
    idx = 0
    while idx < len(text):
        if not text[idx].isspace():
            seen += 1
        idx += 1
    return seen


def ship():
    root = pathlib.Path(__file__).resolve().parent
    line = (root / "entry.txt").read_text(encoding="utf-8").strip()
    visible = audit(line)
    fine = 0 < len(line) <= CAP and visible >= 1
    box = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    box.mkdir(parents=True, exist_ok=True)
    (box / "entry.txt").write_text(line, encoding="utf-8", newline="\n")
    print(json.dumps({
        "status": "pass" if fine else "reject",
        "length": len(line),
        "visible": visible,
        "tag": "week-r60-final",
    }))
    return 0


raise SystemExit(ship())

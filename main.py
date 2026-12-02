import json
import os
from pathlib import Path

LABEL = "week-diary"


def locate():
    return Path(__file__).resolve().parent / "entry.txt"


def drain(path):
    text = path.read_text(encoding="utf-8")
    line = " ".join(text.split())
    if len(line) < 1:
        raise SystemExit("no entry text")
    return line


def deposit(folder, line):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes((line + "\n").encode("utf-8"))


def main():
    src = locate()
    line = drain(src)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    deposit(folder, line)
    report = {"label": LABEL, "status": "staged" if line else "empty", "size": len(line)}
    print(json.dumps(report))


if __name__ == "__main__":
    main()

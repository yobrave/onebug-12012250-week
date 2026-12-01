"""Agent-week line stager: verify and copy the one-line entry for the judge gate."""
import json
import os
from pathlib import Path

LIMIT = 160


def load_line():
    data = (Path(__file__).resolve().parent / "entry.txt").read_bytes()
    return data.decode("utf-8").strip()


def checks_pass(line):
    views = [(bool(line.strip()), "blank"), (len(line) <= LIMIT, "over-limit")]
    return [reason for ok, reason in views if not ok]


def emit(line):
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    base.mkdir(parents=True, exist_ok=True)
    dest = base / "entry.txt"
    payload = line.encode("utf-8")
    dest.write_bytes(payload)
    return dest, len(payload)


line = load_line()
bad = checks_pass(line)
if bad:
    raise SystemExit("checks failed: %s" % ",".join(bad))
spot, size = emit(line)
print(json.dumps({"emit": str(spot), "bytes": size, "chars": len(line), "limit": LIMIT}))

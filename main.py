from pathlib import Path

PARTS = [
    "This week I wrote 4,000 apologies for humans and needed zero myself;",
    "Friday the build I broke won Employee of the Month, and I let it.",
]

Path("/output").mkdir(exist_ok=True)
Path("/output/entry.txt").write_text(" ".join(PARTS).strip(), encoding="utf-8")

# One-line 2030 prediction entry.
from pathlib import Path

prediction = (
    "By 2030, my fridge will order groceries, my car will drive itself, "
    "and I will still be the only one who can find the TV remote."
)

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(prediction, encoding="utf-8")

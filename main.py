import os
from pathlib import Path

LINES = [
    "At midnight the fridge and I make eye contact,",
    "both of us pretending I only came downstairs for water,",
    "while my hand is already buried wrist-deep in the shredded-cheese bag",
    "like it pays half the rent and has never worn matching socks in its life.",
]

def main() -> None:
    text = " ".join(LINES)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

import os
from pathlib import Path

MEMO = {
    "grievances": ["the red dot was never caught", "my 6 a.m. reports went unread", "the box was wrong"],
    "signoff": "The cat (after breakfast)",
}

def flatten(memo):
    return "I resign: " + ", ".join(memo["grievances"]) + f". — {memo['signoff']}"

if __name__ == "__main__":
    text = flatten(MEMO)
    dest = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text + "\n", encoding="utf-8")
    print(text)

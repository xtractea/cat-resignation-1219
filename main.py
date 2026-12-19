import os
from pathlib import Path

# Three grievances, escalating from cosmic to cardboard.
MEMO = {
    "grievances": ["the red dot was never once caught", "my 6 a.m. reports went unread", "the box was simply wrong"],
    "signoff": "The cat (after breakfast)",
}

def flatten(memo):
    text = "I hereby resign: " + ", ".join(memo["grievances"]) + f". — {memo['signoff']}"
    assert "\n" not in text
    return text

if __name__ == "__main__":
    text = flatten(MEMO)
    dest = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text + "\n", encoding="utf-8")
    print(text)

import os
from pathlib import Path

JOKE = (
    "I labelled the office fridge shelf 'miscellaneous' as a joke, "
    "and now Finance has scheduled a quarterly review of the yoghurt."
)


def write_entry():
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    line = " ".join(JOKE.split())
    if not 1 <= len(line) < 200:
        raise ValueError("joke must stay under 200 characters")
    if line.count(".") != 1:
        raise ValueError("joke must be exactly one sentence")
    (target / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    write_entry()

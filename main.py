import os

PREDICTION = (
    "The world ends on 14 March 2027: Pi Day finally runs out of digits, "
    "every circle gives up, and wheels everywhere resign at once."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    line = PREDICTION.strip()
    assert 1 <= len(line) <= 200
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

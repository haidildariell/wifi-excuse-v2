import os

OPENING = "Sorry, I had your call in one hand and your game in the other"
CLOSING = "when the neighbour's microwave sat on my channel like a hen on an egg."
ENTRY = OPENING + " " + CLOSING


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()

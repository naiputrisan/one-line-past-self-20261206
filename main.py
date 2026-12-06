"""Write the one-line entry to /output/entry.txt.

Reads the single line from line.txt (shipped in this repo), strips the
trailing newline, and writes exactly that line to /output/entry.txt.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "line.txt"), "r", encoding="utf-8") as f:
        line = f.read().strip()
    # The gate wants 1-280 non-blank UTF-8 characters; refuse to write
    # anything that would fail it instead of shipping a bad entry.
    if not line or len(line) > 280:
        raise SystemExit("entry line must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

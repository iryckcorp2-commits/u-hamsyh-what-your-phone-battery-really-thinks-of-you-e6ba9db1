"""What Your Phone Battery Really Thinks of You Wins.

Writes one line spoken by a phone battery at 3% to /output/entry.txt.
Pure Python standard library, no network, deterministic output.
The line is 20 words and 122 characters, inside the 25-word brief
and the 1-to-200-character gate.
"""
import os

LINE = (
    "I'm at 3% after watching you pass three chargers for raccoon videos; "
    "even your houseplants think you need an intervention."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    words = len(LINE.split())
    assert 1 <= len(LINE) <= 200 and words <= 25, (len(LINE), words)
    print("wrote %s (%d characters, %d words)" % (path, len(LINE), words))


if __name__ == "__main__":
    main()

"""Replay the 13-column SALAMBO Key 70 transposition (588 declared cells, 294 visible) for salambo1920no463 (Cat. #12118)."""
from collections import Counter
from pathlib import Path
import csv
import json

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "reading.md"}


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def load_key():
    return json.loads(text("key.json"))


def decrypt(ct, order):
    W = len(order)
    N = len(ct)
    q, r = divmod(N, W)
    buf = ["?"] * N
    pos = 0
    for col in order:
        h = q + 1 if col < r else q
        for row in range(h):
            buf[row * W + col] = ct[pos]
            pos += 1
    return "".join(buf)


def measure():
    key = load_key()
    ct = "".join(c for c in text("ciphertext.txt").lower() if c.isalpha() or c == "?")
    assert len(ct) == key["declared_length"]
    grid = decrypt(ct, key["send_to_plain"])
    assert grid == "".join(text("decryption.txt").splitlines())
    rows = list(csv.DictReader(text("alignment.tsv").splitlines(), delimiter="\t"))
    offset = 0
    counts = Counter()
    for row in rows:
        raw = row["received"]
        assert int(row["offset"]) == offset
        assert grid[offset : offset + len(raw)] == raw
        offset += len(raw)
        counts[row["status"]] += 1
    assert offset == len(grid)
    return rows, counts


def mechanical():
    for row in measure()[0]:
        i = int(row["offset"])
        yield str(i), [[(str(i + j + 1), sign) for j, sign in enumerate(row["received"])]]


def reading():
    return {row["offset"]: "[…]" for row in measure()[0]}


if __name__ == "__main__":
    _, counts = measure()
    print(f"588 cells re-enciphered (294 visible, 294 masked). {counts['doubtful']} row spans (decoded, not read).")

"""Replay the complete 28-column MARTA transposition (868 cells, 28x31) and verify alignment."""
from collections import Counter
from pathlib import Path
import csv
import json
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "reading.md"}


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def load_key():
    return json.loads(text("key.json"))


def decrypt(ciphertext, order):
    W = len(order)
    H = len(ciphertext) // W
    assert len(ciphertext) == W * H
    assert sorted(order) == list(range(W))
    cols = [""] * W
    for k, c in enumerate(order):
        cols[c] = ciphertext[k * H : (k + 1) * H]
    return "".join("".join(cols[c][r] for c in range(W)) for r in range(H))


def measure():
    key = load_key()
    ct = "".join(c for c in text("ciphertext.txt").lower() if c.isalpha())
    assert len(ct) == key["declared_length"]
    grid = decrypt(ct, key["readout_order_zero_based"])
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
        if row["status"] != "marker":
            i = int(row["offset"])
            yield str(i), [[(str(i + j + 1), sign) for j, sign in enumerate(row["received"])]]


def reading():
    result = {}
    for row in measure()[0]:
        status = row["status"]
        if status == "marker":
            continue
        result[row["offset"]] = "[…]" if status == "doubtful" else row["letters"]
    return result


if __name__ == "__main__":
    _, counts = measure()
    print(f"868 cells re-enciphered. {counts['exact']} exact, {counts['corrected']} corrected, {counts['doubtful']} doubtful, {counts['marker']} markers.")

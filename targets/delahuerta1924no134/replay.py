"""Replay the 3x10 homophonic coordinate cipher (100 two-digit groups) for Catalogue 11463."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "reading.md"}


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def tokens():
    return text("ciphertext.txt").split()


def load_key():
    return json.loads(text("key.json"))["mapping"]


def measure():
    mp = load_key()
    toks = tokens()
    assert len(toks) == 100
    plain_list = [mp[t].lower() if t in mp else f"[{t}]" for t in toks]
    dec_expected = text("decryption.txt").strip().lower()
    assert "".join(plain_list) == dec_expected
    rows = list(csv.DictReader(text("alignment.tsv").splitlines(), delimiter="\t"))
    counts = Counter()
    offset = 0
    for row in rows:
        off = int(row["offset"])
        n = int(row["len"])
        assert off == offset
        rec = "".join(plain_list[off:off + n])
        assert rec == row["received"], f"{rec} != {row['received']}"
        offset += n
        counts[row["status"]] += 1
    assert offset == len(toks)
    return rows, counts


def mechanical():
    mp = load_key()
    toks = tokens()
    for row in measure()[0]:
        i = int(row["offset"])
        n = int(row["len"])
        pairs = []
        for j in range(n):
            t = toks[i + j]
            pairs.append((t, mp[t].lower() if t in mp else "?"))
        yield str(i), [pairs]


def reading():
    result = {}
    for row in measure()[0]:
        result[row["offset"]] = row["letters"]
    return result


if __name__ == "__main__":
    for line in text("SHA256SUMS.txt").splitlines():
        expected, name = line.split(maxsplit=1)
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == expected, name
    _, counts = measure()
    print(f"100 tokens replayed. {counts['exact']} exact words, {counts['corrected']} marked holes. Checksums match.")

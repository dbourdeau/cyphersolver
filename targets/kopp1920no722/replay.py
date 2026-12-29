"""Replay the 24-column SALAMBO Key 93 transposition (617 cells) and verify alignment."""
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
        h = q + (1 if col < r else 0)
        for row in range(h):
            buf[row * W + col] = ct[pos]
            pos += 1
    return "".join(buf)


def load_stream():
    raw = "".join(c for c in text("ciphertext.txt").lower() if c.isalpha() or c == "?")
    # Explicit 2-group wire slip on p. 53 line 3 (see NOTES.md):
    # 4-letter 'epmt' lacks its 5th letter (R18 C23 of 'proek[t]a' -> 'epmt?'),
    # and 5-letter 'eqnae' carries a spurious scribe-inserted 'n' between the end
    # of C23 ('eq') and the start of C24 ('ae') -> 'eqae'. Net length stays 617.
    assert "aplexepmttoxeoeqnaeokbil" in raw
    return raw.replace("aplexepmttoxeoeqnaeokbil", "aplexepmt?toxeoeqaeokbil", 1)


def measure():
    key = load_key()
    ct = load_stream()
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
    print(f"617 cells re-enciphered. {counts['exact']} exact, {counts['corrected']} corrected, {counts['doubtful']} doubtful, {counts['marker']} markers.")

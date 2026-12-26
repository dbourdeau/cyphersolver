"""Replay the 25-column SALAMBO Key 44 transposition (500 cells, 25x20) and verify alignment."""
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


def decrypt(ct, order):
    W = len(order)
    N = len(ct)
    H = N // W
    assert N == W * H
    assert sorted(order) == list(range(W))
    cols = [""] * W
    for k, c in enumerate(order):
        cols[c] = ct[k * H : (k + 1) * H]
    return "".join("".join(cols[c][r] for c in range(W)) for r in range(H))


def measure():
    key = load_key()
    ct = "".join(c for c in text("ciphertext.txt").lower() if c.isalpha())
    assert len(ct) == key["declared_length"]
    grid = decrypt(ct, key["send_to_plain"])
    assert grid == "".join(text("decryption.txt").splitlines())
    rows = list(csv.DictReader(text("alignment.tsv").splitlines(), delimiter="\t"))
    offset = 0
    counts = Counter()
    for row in rows:
        raw, status = row["received"], row["status"]
        assert int(row["offset"]) == offset
        assert grid[offset : offset + len(raw)] == raw
        offset += len(raw)
        marked = row["letters"]
        clean = re.sub(r"[\[\]]", "", marked)
        if status == "marker":
            assert clean == "x"
        elif status == "doubtful":
            assert marked == "[…]"
        elif status == "corrected":
            assert "[" in marked and "]" in marked
        else:
            assert status == "exact" and raw == marked and "[" not in marked
        counts[status] += 1
    assert offset == len(grid)
    outcome = json.loads(text("profile.json"))["outcome"]
    entry, = outcome["texts"]
    holes = counts["corrected"] + counts["doubtful"]
    total = counts["exact"] + holes
    assert (entry["cipher_words"], entry["holes"]) == (total, holes)
    assert entry["read_share"] == outcome["fraction_read"] == round(counts["exact"] / total, 6)
    return rows, counts


def mechanical():
    for row in measure()[0]:
        if row["status"] != "marker":
            i = int(row["offset"])
            yield str(i), [[(str(i + j + 1), sign) for j, sign in enumerate(row["received"])]]


def reading():
    result = {}
    for row in measure()[0]:
        if row["status"] == "marker":
            continue
        result[row["offset"]] = "[…]" if row["status"] == "doubtful" else row["letters"]
    return result


if __name__ == "__main__":
    _, counts = measure()
    total = counts["exact"] + counts["corrected"] + counts["doubtful"]
    print(
        f"500 cells re-enciphered (25x20). {counts['exact']}/{total} exact whole words, "
        f"{counts['corrected']} corrected, {counts['doubtful']} doubtful, {counts['marker']} markers."
    )

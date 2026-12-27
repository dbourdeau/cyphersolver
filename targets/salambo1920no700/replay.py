"""Deterministic replay for Viktor Kopp SALAMBO radiogram no. 700 (9 Dec 1920, Cat. #6638).

Applies unchanged frozen 25-column SALAMBO Key 79 (targets/chicherin1920no7423/key.json)
with two 5-character missing-group gaps inserted at exact group boundaries (after group 59
at offset 295 and after group 108 at offset 540) to restore the declared 595-cell grid.
"""
from collections import Counter
from pathlib import Path
import csv
import json
import re
import sys

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.json",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def build_stream():
    key = json.loads(text("key.json"))
    raw = "".join(
        c
        for line in text("ciphertext.txt").splitlines()
        if not line.startswith("#")
        for c in line.lower()
        if c.isalpha() or c == "?"
    )
    assert len(raw) == 585, len(raw)
    s = raw
    for gap in sorted(key["gap_insertions"], key=lambda g: g["wire_offset"], reverse=True):
        off = gap["wire_offset"]
        s = s[:off] + "?" * gap["length"] + s[off:]
    assert len(s) == key["declared_length"], len(s)
    return s, key


def decrypt_rows(stream, w2p):
    W = len(w2p)
    L = len(stream)
    q, rem = divmod(L, W)
    pos = 0
    cols = [""] * W
    for b in range(W):
        c = w2p[b]
        h = q + (1 if c < rem else 0)
        cols[c] = stream[pos : pos + h]
        pos += h
    rows = []
    for r in range(q + (1 if rem else 0)):
        cmax = rem if r == q else W
        rows.append("".join(cols[c][r] for c in range(cmax)))
    return rows


def load_grid(write=False):
    stream, key = build_stream()
    rows = decrypt_rows(stream, key["readout_order_zero_based"])
    out_text = "\n".join(rows) + "\n"
    target = HERE / "decryption.txt"
    if write:
        target.write_text(out_text, encoding="utf-8", newline="\n")
    else:
        assert target.read_text(encoding="utf-8") == out_text, "decryption.txt mismatch"
    return rows


def measure():
    rows = load_grid()
    grid = "".join(rows)
    arows = list(csv.DictReader(text("alignment.tsv").splitlines(), delimiter="\t"))
    offset = 0
    counts = Counter()
    for row in arows:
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
            assert status == "exact" and raw == marked and "[" not in marked and "?" not in raw
        counts[status] += 1
    assert offset == len(grid)
    outcome = json.loads(text("profile.json"))["outcome"]
    entry, = outcome["texts"]
    holes = counts["corrected"] + counts["doubtful"]
    total = counts["exact"] + holes
    assert (entry["cipher_words"], entry["holes"]) == (total, holes)
    assert entry["read_share"] == outcome["fraction_read"] == round(counts["exact"] / total, 6)
    return arows, counts


def mechanical():
    for row in measure()[0]:
        if row["status"] != "marker":
            i = int(row["offset"])
            yield str(i), [[(str(i + j + 1), (None if sign == "?" else sign)) for j, sign in enumerate(row["received"])]]


def reading():
    result = {}
    for row in measure()[0]:
        if row["status"] == "marker":
            continue
        if row["status"] == "doubtful":
            parts = [p for p in row["received"].split("?") if p]
            result[row["offset"]] = " ".join("[…]" for _ in parts) if parts else "[…]"
        else:
            result[row["offset"]] = row["letters"]
    return result


if __name__ == "__main__":
    if "--write" in sys.argv:
        load_grid(write=True)
    _, counts = measure()
    total = counts["exact"] + counts["corrected"] + counts["doubtful"]
    print(
        f"salambo1920no700: 595 cells replayed. {counts['exact']}/{total} exact whole words, "
        f"{counts['corrected']} corrected, {counts['doubtful']} doubtful, {counts['marker']} markers."
    )

"""Replay frozen 24-column SALAMBO Key 93 on radiogram 798 (indicator 93809, 725 received / 809 declared cells)."""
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


def load_grid():
    key = json.loads(text("key.json"))
    ct = "".join(c for c in text("ciphertext.txt").lower() if c.isalpha() or c == "?")
    W = key["width"]
    N = key["declared_length"]
    order = key["readout_order_zero_based"]
    assert len(ct) == key["received_length"]
    for gap in sorted(key.get("gap_insertions", []), key=lambda g: g["wire_offset"], reverse=True):
        off = gap["wire_offset"]
        ct = ct[:off] + "?" * gap["length"] + ct[off:]
    s_full = ct + "?" * (N - len(ct))
    bh, rem = divmod(N, W)
    cols = [""] * W
    off = 0
    for c in order:
        h = bh + (1 if c < rem else 0)
        cols[c] = s_full[off : off + h]
        off += h
    rows = ["".join(cols[c][r] for c in range(W) if r < len(cols[c])) for r in range(bh + 1)]
    assert rows == text("decryption.txt").splitlines()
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
    _, counts = measure()
    total = counts["exact"] + counts["corrected"] + counts["doubtful"]
    print(
        f"Replayed 809 grid cells (725 received letters, 84 missing/gap cells). "
        f"{counts['exact']}/{total} exact whole words, {counts['corrected']} corrected, "
        f"{counts['doubtful']} doubtful, {counts['marker']} markers."
    )

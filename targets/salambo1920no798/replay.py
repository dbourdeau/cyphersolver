"""Replay frozen 24-column SALAMBO Key 93 projection on radiogram 798 (indicator 93809, 729/809 cells)."""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "reading.md"}


def load_grid():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    ct = "".join(c for c in (HERE / "ciphertext.txt").read_text(encoding="utf-8").lower() if c.isalpha() or c == "?")
    W = key["width"]
    N = key["declared_length"]
    order = key["readout_order_zero_based"]
    assert len(ct) == key["received_length"]
    s_full = ct + "?" * (N - len(ct))
    bh, rem = divmod(N, W)
    cols = [""] * W
    off = 0
    for c in order:
        h = bh + (1 if c < rem else 0)
        cols[c] = s_full[off : off + h]
        off += h
    rows = ["".join(cols[c][r] for c in range(W) if r < len(cols[c])) for r in range(bh + 1)]
    assert rows == (HERE / "decryption.txt").read_text(encoding="utf-8").splitlines()
    return rows


def mechanical():
    rows = load_grid()
    pos = 1
    for i, row in enumerate(rows, 1):
        units = [(str(pos + j), ch) for j, ch in enumerate(row) if ch != "?"]
        pos += len(row)
        if units:
            yield f"row_{i:02d}", [units]


def reading():
    rows = load_grid()
    out = {}
    for i, row in enumerate(rows, 1):
        s = "".join(ch for ch in row if ch != "?")
        if s:
            out[f"row_{i:02d}"] = s
    return out


if __name__ == "__main__":
    rows = load_grid()
    print(f"Replayed {len(rows)} rows (809 grid cells, 726 received letters, 83 masked/missing cells).")

"""Deterministic replay for Viktor Kopp SALAMBO radiogram no. 700 (9 Dec 1920, Cat. #6638).

Applies unchanged frozen 25-column SALAMBO Key 79 (targets/chicherin1920no7423/key.json)
with two 5-character missing-group gaps inserted at exact group boundaries (after group 56
at offset 280 and after group 108 at offset 540) to restore the declared 595-cell grid.
"""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.json (unchanged frozen SALAMBO Key 79 from targets/chicherin1920no7423)",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}


def build_stream():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    raw = "".join(
        c
        for line in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines()
        if not line.startswith("#")
        for c in line.lower()
        if c.isalpha() or c == "?"
    )
    assert len(raw) == 585, len(raw)
    # Insert gaps in descending offset order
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
    rows = load_grid(write="--write" in sys.argv)
    known = sum(ch != "?" for r in rows for ch in r)
    print(f"salambo1920no700: {len(rows)} rows, {known}/595 non-gap cells replayed.")

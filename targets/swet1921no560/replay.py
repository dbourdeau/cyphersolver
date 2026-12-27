"""Deterministic replay for Soviet SWET radiogram no. 560 (23 June 1921, Cat. #6629).

Applies the frozen SWET dinome table (key.tsv, identical to targets/swet1921/key.tsv)
and frozen width-30 columnar transposition Order 018 (targets/swet1921/pool.tsv)
selected directly by the wire's own early and late indicators (a=018, b=018, c=814, e=814).
"""

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv and key.json (frozen Order 018 from targets/swet1921)",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

COUNTERS = {"00025", "00020", "00075", "00100", "00125"}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes()
    return hashlib.sha256(data.replace(b"\r", b"")).hexdigest()


def load_key():
    assert digest("key.tsv") == "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"
    return {
        r["pair"]: r["text"]
        for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
    }


def load_fields():
    tokens = " ".join(
        line for line in read("ciphertext.txt").splitlines() if not line.startswith("#")
    ).split()
    opener, rest = tokens[0], tokens[1:]
    assert opener == "465028"
    fields = []
    for tok in rest:
        if tok in COUNTERS:
            continue
        if tok == "058632":
            fields.append("58632")
        else:
            fields.append(tok)
    assert len(fields) == 167, len(fields)
    return fields


def unwrap(fields):
    seq = []
    for i, field in enumerate(fields):
        assert len(field) == 5, (i + 1, field)
        if i in (len(fields) - 3, len(fields) - 2):
            continue
        for d, ch in enumerate(field, 1):
            if i < 10 and d == 3:
                continue
            seq.append((ch, f"{i + 1}.{d}"))
    assert len(seq) == 815, len(seq)
    return seq


def invert(seq, order, fill, key_map):
    width = len(order)
    seq = seq[: len(seq) - fill]
    size = len(seq)
    assert size == 814 and size % 2 == 0
    row = [None] * size
    positions = (i for col in order for i in range(col, size, width))
    for pos, item in zip(positions, seq, strict=True):
        row[pos] = item
    out = []
    for (a, x), (b, y) in zip(row[::2], row[1::2], strict=True):
        pair = a + b
        out.append((x, y, pair, key_map.get(pair, "?")))
    return out


def decode_rows():
    key_map = load_key()
    meta = json.loads(read("key.json"))
    fields = load_fields()
    seq = unwrap(fields)
    rows = invert(seq, meta["order"], meta["fill"], key_map)
    text = "".join(txt for _, _, _, txt in rows)
    assert (ROOT / "decryption.txt").read_text(encoding="utf-8") == text + "\n"
    return rows, text


def mechanical():
    rows, _ = decode_rows()
    units = [(f"{x}+{y}", txt) for x, y, _, txt in rows if txt != "?"]
    yield "swet1921no560", [units]


def reading():
    rows, _ = decode_rows()
    return {"swet1921no560": "".join(txt for _, _, _, txt in rows if txt != "?")}


if __name__ == "__main__":
    rows, text = decode_rows()
    known = sum(1 for _, _, _, t in rows if t != "?")
    print(f"swet1921no560: {known}/{len(rows)} dinomes decoded ({len(text)} chars)")

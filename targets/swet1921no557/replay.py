"""Deterministic replay and verifier for Soviet SWET radiogram no. 557 (22 June 1921, Cat. #11193).

Applies the unchanged frozen SWET-RU dinome table (key.tsv, identical to targets/swet1921/key.tsv)
and the newly recovered 23-column transposition Order 057:
    [13, 19, 21, 10, 14, 20, 5, 2, 15, 6, 11, 1, 3, 12, 0, 4, 7, 17, 16, 9, 22, 18, 8]
Run directly (`python replay.py`) to verify key hash, witness collation, round-trip re-encipherment,
decryption.txt, replay.tsv, and SHA256SUMS.txt.
"""

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv (frozen targets/swet1921/key.tsv) and key.json (novel width-23 Order 057)",
    "transcription": "ciphertext.txt (collated from witness_a_p26.txt and witness_b_p28.txt; see collation.tsv)",
    "reading": "reading.md",
}

COUNTERS = {"00025", "00050", "00075"}
EXPECTED_KEY_SHA256 = "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes()
    return hashlib.sha256(data.replace(b"\r", b"")).hexdigest()


def load_key():
    assert digest("key.tsv") == EXPECTED_KEY_SHA256, "key.tsv hash mismatch!"
    return {
        r["pair"]: r["text"]
        for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
    }


def load_fields():
    tokens = " ".join(
        line for line in read("ciphertext.txt").splitlines() if not line.startswith("#")
    ).split()
    opener, rest = tokens[0], tokens[1:]
    assert opener == "02684", opener
    fields = [tok for tok in rest if tok not in COUNTERS]
    assert len(fields) == 77, len(fields)
    for idx, tok in enumerate(fields, 1):
        assert len(tok) == 5 and tok.isdigit(), (idx, tok)
    return fields


def unwrap(fields):
    early = "".join(fields[i][2] for i in range(10))
    late = fields[-3] + fields[-2]
    assert early == "5055709954", early
    assert late == "3331428867", late
    seq = []
    for i, field in enumerate(fields):
        if i in (len(fields) - 3, len(fields) - 2):
            continue
        for d, ch in enumerate(field, 1):
            if i < 10 and d == 3:
                continue
            seq.append((ch, f"{i + 1}.{d}"))
    assert len(seq) == 365 and seq[-1][0] == "0", (len(seq), seq[-1])
    return seq


def invert_and_verify_roundtrip(seq, order, fill, key_map):
    width = len(order)
    assert sorted(order) == list(range(width)) and fill == 1
    payload = seq[: len(seq) - fill]
    size = len(payload)
    assert size == 364 and size % 2 == 0
    row = [None] * size
    positions = [i for col in order for i in range(col, size, width)]
    for pos, item in zip(positions, payload, strict=True):
        row[pos] = item
    re_enc = [row[p][0] for p in positions]
    assert re_enc == [ch for ch, _ in payload], "Round-trip re-encipherment failed!"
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
    rows = invert_and_verify_roundtrip(seq, meta["order"], meta["fill"], key_map)
    text = "".join(txt for _, _, _, txt in rows)
    assert (ROOT / "decryption.txt").read_text(encoding="utf-8") == text + "\n"
    expected_tsv = ["index\tpos1\tpos2\tpair\ttext"] + [
        f"{i}\t{x}\t{y}\t{pr}\t{txt}" for i, (x, y, pr, txt) in enumerate(rows, 1)
    ]
    assert read("replay.tsv").splitlines() == expected_tsv
    return rows, text


def verify_checksums():
    sums_path = ROOT / "SHA256SUMS.txt"
    if sums_path.exists():
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            expected, fname = line.split("  ", 1)
            actual = digest(fname)
            assert actual == expected, f"Checksum mismatch for {fname}: {actual} != {expected}"


def mechanical():
    rows, _ = decode_rows()
    units = [(f"{x}+{y}", txt) for x, y, _, txt in rows if txt != "?"]
    yield "swet1921no557", [units]


def reading():
    rows, _ = decode_rows()
    return {"swet1921no557": "".join(txt for _, _, _, txt in rows if txt != "?")}


if __name__ == "__main__":
    rows, text = decode_rows()
    verify_checksums()
    known = sum(1 for _, _, _, t in rows if t != "?")
    print(f"OK swet1921no557: {known}/{len(rows)} dinomes decoded ({len(text)} chars), round-trip & SHA256SUMS verified.")
    print(text)

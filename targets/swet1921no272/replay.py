"""Replay SWET dispatch 272 (catalogue #6457) with frozen swet1921 key and order 090b."""
from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading_lines.tsv",
}

ORDER_090B = [20, 16, 9, 11, 5, 13, 2, 21, 12, 17, 8, 1, 10, 15, 19, 0, 14, 4, 6, 7, 3, 18]
FILL = 1
MISSING_BODY_POS = 2

def _load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("pair\t"):
            continue
        p, t, *_ = line.split("\t")
        key[p] = t
    return key

def _load_groups():
    out = []
    for line in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        for tok in line.split():
            if tok != "00025":
                out.append(tok)
    return out

def _decode_pairs():
    key = _load_key()
    body = _load_groups()[1:]
    body = body[:MISSING_BODY_POS] + ["?????"] + body[MISSING_BODY_POS:]
    seq = []
    for i, s in enumerate(body):
        if i < 10:
            s_out = s[:2] + s[3:]
        elif i in (len(body) - 3, len(body) - 2):
            continue
        else:
            s_out = s
        seq.extend(list(s_out))
    sub = seq[:len(seq) - FILL]
    w = len(ORDER_090B)
    row = ["?"] * len(sub)
    for pos, ch in zip([i for col in ORDER_090B for i in range(col, len(sub), w)], sub):
        row[pos] = ch
    pairs = ["".join(row[j:j+2]) for j in range(0, len(row), 2)]
    return [(p, key.get(p, None) if "?" not in p else None) for p in pairs]

def mechanical():
    return [("1", [_decode_pairs()])]

def reading():
    lines = {}
    with open(HERE / "reading_lines.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            lines[r["line"]] = r["reading"]
    return lines

if __name__ == "__main__":
    units = _decode_pairs()
    txt = "".join(v if v is not None else "?" for _, v in units)
    expected = (HERE / "decryption.txt").read_text(encoding="utf-8").strip()
    assert txt == expected, f"Mismatch:\n{txt}\nvs\n{expected}"
    print(f"OK swet1921no272 (#6457): {len(units)} pairs, exact match to decryption.txt")
    print(txt)

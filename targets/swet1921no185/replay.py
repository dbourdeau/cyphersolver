"""Replay dispatch 185 (catalogue 11200) with fixed swet1921 key."""
from pathlib import Path
import csv, json, re

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading_lines.tsv",
}

ORDER_072 = [14, 15, 5, 4, 8, 7, 10, 18, 3, 11, 6, 1, 16, 0, 13, 2, 9, 19, 17, 12]
FILL = 2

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
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        for tok in line.split():
            if tok != "00025":
                out.append(tok)
    return out

def _decode_pairs():
    key = _load_key()
    g = _load_groups()[1:]
    seq = []
    for i, s in enumerate(g):
        if i < 10:
            s_out = s[:2] + s[3:]
        elif i in (len(g) - 3, len(g) - 2):
            continue
        else:
            s_out = s
        seq.extend(list(s_out))
    sub = seq[:len(seq) - FILL]
    w = len(ORDER_072)
    row = ["?"] * len(sub)
    for pos, ch in zip([i for col in ORDER_072 for i in range(col, len(sub), w)], sub):
        row[pos] = ch
    pairs = ["".join(row[j:j+2]) for j in range(0, len(row), 2)]
    return [(p, key.get(p, None) if "?" not in p else None) for p in pairs]

def mechanical():
    units = _decode_pairs()
    return [("1", [units])]

def reading():
    lines = {}
    with open(HERE / "reading_lines.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            # Convert {x} to [x] so docs/_replay.py recognises inferred letter as marked
            lines[r["line"]] = r["reading"].replace("{", "[").replace("}", "]")
    return lines

if __name__ == "__main__":
    units = _decode_pairs()
    txt = "".join(v if v is not None else "?" for _, v in units)
    expected = (HERE / "decryption.txt").read_text(encoding="utf-8").strip()
    assert txt == expected, f"Mismatch:\n{txt}\nvs\n{expected}"
    print(f"OK swet1921no185: {len(units)} pairs, exact match to decryption.txt")
    print(txt)

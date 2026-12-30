"""Mechanical replay adapter for montholon1589 (BnF Francais 4715, ff. 50r, 81r, 83r).

Each of the three letters has one contiguous bare cipher block; all lines of each block
are joined so words split across manuscript line breaks align whole.
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1589oct30.txt, transcription_1589nov08.txt, transcription_1589nov.txt",
    "reading": "reading_1589oct30.md, reading_1589nov08.md, reading_1589nov.md",
}

DOCS = [
    ("L1-f50r", "transcription_1589oct30.txt", "reading_1589oct30.md"),
    ("L2-f81r", "transcription_1589nov08.txt", "reading_1589nov08.md"),
    ("L3-f83r", "transcription_1589nov.txt", "reading_1589nov.md"),
]


def load_key():
    mp = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            kind = row["kind"].strip()
            if kind == "open" or val == "?":
                mp[sign] = None
            elif val == "-":
                mp[sign] = ""
            else:
                mp[sign] = val.lower()
    return mp


def load_tokens(fname):
    toks = []
    for raw in (HERE / fname).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        _, body = s.split("\t", 1)
        toks.extend(body.strip().split())
    return toks


def mechanical():
    mp = load_key()
    for pid, fname, _ in DOCS:
        toks = load_tokens(fname)
        pairs = [(t, mp[t]) for t in toks]
        yield pid, [pairs]


def extract_cipher_block(md_path):
    text = md_path.read_text(encoding="utf-8")
    if "\n---\n" in text:
        text = text.split("\n---\n", 1)[1]
    spans = re.findall(r"⟦(.*?)⟧", text, flags=re.S)
    assert len(spans) == 1, f"Expected 1 cipher block in {md_path.name}, got {len(spans)}"
    sp = re.sub(r"\s+", " ", spans[0]).strip()
    return sp


def reading():
    out = {}
    for pid, _, rname in DOCS:
        out[pid] = extract_cipher_block(HERE / rname)
    return out


if __name__ == "__main__":
    n_toks = sum(len(w) for _, words in mechanical() for w in words)
    r = reading()
    print(f"Prepared {len(r)} passages ({n_toks} cipher tokens).")

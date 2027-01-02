"""Mechanical replay adapter for dodieu1528 (BnF Français 20506, ff. 49r-50r and ff. 52r-53r).

Groups contiguous cipher lines (separated only by clear-text interruptions in the manuscript)
into passages so words split across manuscript line breaks stay whole during alignment.
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1528jul26.txt, transcription_1529jun15.txt",
    "reading": "reading_1528jul26.md, reading_1529jun15.md",
}

# Contiguous cipher passages mapped to line IDs in the two transcriptions
PASSAGES = [
    # Letter 1: 27 July 1528 (ff. 49r-50r)
    ("L1-P01", "transcription_1528jul26.txt", ["49r-01", "49r-02a"]),
    ("L1-P02", "transcription_1528jul26.txt", ["49r-02b", "49r-03", "49r-04", "49r-05", "49r-06", "49r-07a"]),
    ("L1-P03", "transcription_1528jul26.txt", ["49r-07b", "49r-08", "49r-09", "49r-10", "49r-11", "49r-12"]),
    ("L1-P04", "transcription_1528jul26.txt", ["49r-13", "49r-14", "49r-15", "49r-16", "49r-17", "49r-18a"]),
    ("L1-P05", "transcription_1528jul26.txt", ["49r-18b", "49r-19", "49r-20", "49v-01", "49v-02", "49v-03", "49v-04", "49v-05"]),
    ("L1-P06", "transcription_1528jul26.txt", ["49v-06", "49v-07"]),
    ("L1-P07", "transcription_1528jul26.txt", ["49v-08"]),
    ("L1-P08", "transcription_1528jul26.txt", ["49v-09", "49v-10", "49v-11", "49v-12"]),
    ("L1-P09", "transcription_1528jul26.txt", ["49v-13", "49v-14", "49v-15", "50r-01", "50r-02", "50r-03a", "50r-03b", "50r-04", "50r-05", "50r-06"]),
    # Letter 2: 15 June 1529 (ff. 52r-53r)
    ("L2-P01", "transcription_1529jun15.txt", ["52r-01", "52r-02", "52r-03", "52r-04", "52r-05"]),
    ("L2-P02", "transcription_1529jun15.txt", ["52r-06", "52r-07", "52r-08a"]),
    ("L2-P03", "transcription_1529jun15.txt", ["52r-08b", "52r-09", "52r-10", "52r-11a"]),
    ("L2-P04", "transcription_1529jun15.txt", ["52r-11b", "52r-12a"]),
    ("L2-P05", "transcription_1529jun15.txt", ["52r-12b", "52r-13a"]),
    ("L2-P06", "transcription_1529jun15.txt", ["52r-13b", "52r-14", "52r-15"]),
    ("L2-P07", "transcription_1529jun15.txt", ["52r-16a"]),
    ("L2-P08", "transcription_1529jun15.txt", ["52r-16b", "52r-17a"]),
    ("L2-P09", "transcription_1529jun15.txt", ["52r-17b", "52r-18", "52v-01", "52v-02"]),
    ("L2-P10", "transcription_1529jun15.txt", ["52v-03", "52v-04", "52v-05", "52v-06", "52v-07", "52v-08"]),
    ("L2-P11", "transcription_1529jun15.txt", ["52v-09", "53r-01"]),
    ("L2-P12", "transcription_1529jun15.txt", ["53r-02", "53r-03", "53r-04"]),
    ("L2-P13", "transcription_1529jun15.txt", ["53r-05", "53r-06", "53r-07"]),
    ("L2-P14", "transcription_1529jun15.txt", ["53r-08", "53r-09a", "53r-09b", "53r-10", "53r-11"]),
    ("L2-P15", "transcription_1529jun15.txt", ["53r-12", "53r-13"]),
    ("L2-P16", "transcription_1529jun15.txt", ["53r-14"]),
    ("L2-P17", "transcription_1529jun15.txt", ["53r-15", "53r-16", "53r-17"]),
]


def load_key():
    mp = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            mp[sign] = "" if val == "-" else val.lower()
    return mp


def load_lines(name):
    out = {}
    for raw in (HERE / name).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        lbl, body = s.split("\t", 1)
        out[lbl.strip()] = body.strip().split()
    return out


def mechanical():
    mp = load_key()
    cache = {}
    for pid, fname, lids in PASSAGES:
        if fname not in cache:
            cache[fname] = load_lines(fname)
        toks = []
        for lid in lids:
            toks.extend(cache[fname][lid])
        pairs = [(t, mp.get(t, None)) for t in toks]
        yield pid, [pairs]


def extract_cipher_passages(md_path):
    text = md_path.read_text(encoding="utf-8")
    if "\n---\n" in text:
        text = text.split("\n---\n", 1)[1]
    # Strip folio headings that appear inside a single cipher passage
    text = re.sub(r"\n+### f\. [^\n]+\n+", " ", text)
    # Collapse single/multiple newlines inside ⟦...⟧
    raw_spans = re.findall(r"⟦(.*?)⟧", text, flags=re.S)
    out = []
    for sp in raw_spans:
        # Remove curly braces around resolved nomenclator codewords so replay compares letters directly
        sp = sp.replace("{", "").replace("}", "")
        sp = re.sub(r"\s+", " ", sp).strip()
        # Handle hyphen-like apostrophes by keeping standard spaces; _replay.py strips apostrophes/punctuation
        out.append(sp)
    return out


def reading():
    l1 = extract_cipher_passages(HERE / "reading_1528jul26.md")
    l2 = extract_cipher_passages(HERE / "reading_1529jun15.md")
    assert len(l1) == 9, f"Expected 9 passages in Letter 1, got {len(l1)}"
    assert len(l2) == 17, f"Expected 17 passages in Letter 2, got {len(l2)}"
    out = {}
    for i, text in enumerate(l1, 1):
        out[f"L1-P{i:02d}"] = text
    for i, text in enumerate(l2, 1):
        out[f"L2-P{i:02d}"] = text
    return out


if __name__ == "__main__":
    n_toks = sum(len(w) for _, words in mechanical() for w in words)
    r = reading()
    print(f"Prepared {len(r)} passages ({n_toks} cipher tokens).")

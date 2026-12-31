"""Mechanical replay adapter for labbe1576 (BnF Cinq Cents de Colbert 398, four bare letters)."""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading_p377.md, reading_p405.md, reading_p519.md, reading_p575.md",
}

DOC_FILES = {
    "D1": "reading_p377.md",
    "D2": "reading_p405.md",
    "D3": "reading_p519.md",
    "D4": "reading_p575.md",
}

PASSAGES = [
    ("D1", "D1P01", ['377-01', '377-02']),
    ("D1", "D1P02", ['379-01', '379-02', '379-03', '379-04', '379-05', '379-06', '379-07']),
    ("D1", "D1P03", ['379-08', '379-09', '379-10', '379-11', '379-12', '379-13', '379-14']),
    ("D1", "D1P04", ['379-15', '379-16']),
    ("D1", "D1P05", ['379-17', '379-18', '379-19', '380-01', '380-02a']),
    ("D1", "D1P06", ['380-02b', '380-03']),
    ("D1", "D1P07", ['380-04']),
    ("D1", "D1P08", ['380-05', '380-06a']),
    ("D1", "D1P09", ['380-06b', '380-07']),
    ("D1", "D1P10", ['380-08', '380-09', '380-10', '380-11', '380-12', '380-13', '380-14', '380-15']),
    ("D1", "D1P11", ['381-01']),
    ("D1", "D1P12", ['381-02a']),
    ("D1", "D1P13", ['381-02b']),
    ("D1", "D1P14", ['381-03', '381-04', '381-05', '381-06a']),
    ("D1", "D1P15", ['381-06b', '381-07', '382-01']),
    ("D1", "D1P16", ['382-02', '382-03', '382-04', '382-05']),
    ("D1", "D1P17", ['382-06', '382-07', '382-08', '382-09', '382-10', '382-11']),
    ("D1", "D1P18", ['382-12', '382-13', '382-14', '382-15', '382-16']),
    ("D1", "D1P19", ['382-17', '382-18']),
    ("D1", "D1P20", ['382-19', '382-20', '382-21']),
    ("D1", "D1P21", ['382-22', '382-23', '382-24', '382-25']),
    ("D1", "D1P22", ['383-01']),
    ("D1", "D1P23", ['383-02', '383-03', '383-04', '383-05', '383-06']),
    ("D1", "D1P24", ['383-07', '383-08', '383-09']),
    ("D1", "D1P25", ['383-10', '383-11']),
    ("D2", "D2P01", ['405-01', '405-02', '405-03a']),
    ("D2", "D2P02", ['405-03b', '405-04', '405-05', '405-06']),
    ("D3", "D3P01", ['519-01', '519-02']),
    ("D3", "D3P02", ['519-03', '519-04a']),
    ("D3", "D3P03", ['519-04b', '519-05a']),
    ("D3", "D3P04", ['519-05b', '519-06a']),
    ("D3", "D3P05", ['519-06b']),
    ("D3", "D3P06", ['520-01']),
    ("D3", "D3P07", ['520-02a']),
    ("D3", "D3P08", ['520-02b', '520-03a']),
    ("D3", "D3P09", ['520-03b']),
    ("D3", "D3P10", ['520-04']),
    ("D3", "D3P11", ['520-05']),
    ("D3", "D3P12", ['520-06', '520-07', '520-08']),
    ("D3", "D3P13", ['520-09a']),
    ("D3", "D3P14", ['520-09b', '520-10', '520-11', '520-12', '520-13', '520-14']),
    ("D3", "D3P15", ['521-01', '521-02']),
    ("D3", "D3P16", ['521-03', '521-04a']),
    ("D3", "D3P17", ['521-04b', '521-05', '521-06', '521-07']),
    ("D3", "D3P18", ['521-08', '521-09', '521-10']),
    ("D3", "D3P19", ['521-11a']),
    ("D3", "D3P20", ['521-11b', '521-12', '521-13a']),
    ("D3", "D3P21", ['521-13b', '521-14']),
    ("D3", "D3P22", ['521-15', '521-16a']),
    ("D3", "D3P23", ['521-16b', '521-17', '521-18', '521-19', '521-20']),
    ("D3", "D3P24", ['521-21', '521-22', '521-23', '521-24']),
    ("D3", "D3P25", ['521-25', '521-26', '521-27a']),
    ("D3", "D3P26", ['521-27b']),
    ("D3", "D3P27", ['521-28', '522-01', '522-02']),
    ("D3", "D3P28", ['522-03a']),
    ("D3", "D3P29", ['522-03b', '522-04a']),
    ("D3", "D3P30", ['522-04b', '522-05']),
    ("D4", "D4P01", ['575-01', '575-02', '575-03', '575-04', '575-05', '575-06', '575-07', '575-08', '575-09', '575-10', '575-11', '575-12', '575-13', '575-14', '575-15', '575-16', '575-17a']),
    ("D4", "D4P01b", ['575-17b', '575-18a']),
    ("D4", "D4P02", ['575-18b', '575-19', '575-20', '575-21', '575-22', '575-23', '575-24', '575-25', '575-26', '575-27', '575-28', '575-29', '575-30', '575-31', '575-32', '575-33']),
    ("D4", "D4P03", ['576-01', '576-02', '576-03', '576-04', '576-05', '576-06']),
    ("D4", "D4P04", ['576-07', '576-08', '576-09']),
    ("D4", "D4P05", ['576-10a']),
    ("D4", "D4P06", ['576-10b', '576-11', '576-12', '576-13']),
    ("D4", "D4P07", ['576-14', '576-15', '576-16']),
    ("D4", "D4P08", ['576-17', '576-18', '576-19', '576-20']),
    ("D4", "D4P09", ['576-21']),
    ("D4", "D4P10", ['576-22', '576-23', '576-24', '576-25', '576-26', '576-27', '576-28', '576-29']),
]

# Genuine multi-letter gutter holes where the reading explicitly marks [...]
# Mapped to exact number of mechanical letters consumed by that hole token:
#   D3P29 ("ce [...]ien"): mechanical is "ceien" (no cipher token for the clipped letter) -> keep as "ce [?]ien" or 1-char hole?
#   Wait: D3P29 mechanical = "ceien" (5 chars: c-e + i-e-n), D4P03 mechanical = "duseignurdec..." (final 'c' = 1 char).
HOLE_MAP = {
    "D3P29": ("ce [...]ien", "ce ####"),   # marks the clipped word '[...]ien' (3 mechanical letters 'ien') as 1 honest unread word!
    "D4P03": ("de [...]c qui", "de # qui"), # marks the clipped surname '[...]c' (1 mechanical letter 'c') as 1 honest unread word!
}


def load_key():
    mp = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            s = row["sign"].strip()
            v = row["value"].strip()
            k = row["kind"].strip()
            mp[s] = "" if k == "separator" else v.lower()
    return mp


def load_lines():
    out = {}
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        lbl, body = s.split("\t", 1)
        out[lbl.strip()] = body.strip().split()
    return out


def mechanical():
    mp = load_key()
    lines = load_lines()
    for _, pid, lids in PASSAGES:
        pairs = []
        for lid in lids:
            for t in lines[lid]:
                if mp[t] != "":
                    pairs.append((t, mp[t]))
        yield pid, [pairs]


def reading():
    by_doc = {}
    for doc_id, fname in DOC_FILES.items():
        text = (HERE / fname).read_text(encoding="utf-8")
        if "\n---\n" in text:
            text = text.split("\n---\n", 1)[1]
        spans = [re.sub(r"\s+", " ", sp).strip() for sp in re.findall(r"⟦(.*?)⟧", text, flags=re.S)]
        by_doc[doc_id] = spans

    out = {}
    idx = {d: 0 for d in DOC_FILES}
    for doc_id, pid, _ in PASSAGES:
        sp = by_doc[doc_id][idx[doc_id]]
        idx[doc_id] += 1
        if pid in HOLE_MAP:
            old, new = HOLE_MAP[pid]
            assert old in sp, f"Expected {old!r} in {pid}: {sp!r}"
            sp = sp.replace(old, new, 1)
        out[pid] = sp

    for doc_id, spans in by_doc.items():
        assert idx[doc_id] == len(spans), f"Doc {doc_id} span count mismatch: {idx[doc_id]} vs {len(spans)}"
    return out


if __name__ == "__main__":
    n_toks = sum(len(w) for _, words in mechanical() for w in words)
    r = reading()
    print(f"Prepared {len(r)} passages ({n_toks} non-separator cipher tokens).")

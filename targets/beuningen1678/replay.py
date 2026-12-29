"""Adapter for docs/_replay.py covering all three 1678 letters in targets/beuningen1678."""
import os, pathlib, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "april1678"))
import decode as _apr
sys.path.remove(os.path.join(HERE, "april1678"))

DIVIDED = True
SOURCES = {
    "key": ["key.tsv", "april1678/key_additions.tsv"],
    "transcription": ["transcription.txt", "april1678/1678-04-16_transcription.txt", "april1678/1678-04-19_transcription.txt"],
    "reading": ["reading_nl.md", "april1678/1678-04-16_reading.md", "april1678/1678-04-19_reading.md"],
}

def _feb_mechanical(K):
    words, cur = [], []
    for l in open(os.path.join(HERE, "transcription.txt"), encoding="utf-8").read().splitlines():
        if l.startswith("#") or not l.strip(): continue
        _, t = l.split("	", 1)
        t = re.sub(r"\{[^}]*\}", "|", t)
        for x in re.finditer(r"([abcdf]?)\s?(\d+)\s*([.,:]?)|\|", t):
            if x.group(0) == "|":
                if cur: words.append(cur); cur = []
                continue
            cur.append(x.group(1) + x.group(2))
            if x.group(3) != ",":
                words.append(cur); cur = []
    # Match decode.py: d561 and kondi (8,22,80,72,62) are writer slips marked as holes in reading_nl.md
    out = []
    for w in words:
        if w == ["d561"] or w == ["8", "22", "80", "72", "62"]:
            out.append([("-".join(w), None)])
        elif len(w) == 1 and (not w[0].isdigit() or int(w[0]) >= 100):
            out.append([(w[0], K[w[0]])])
        else:
            out.append([(c, K[c]) for c in w])
    return out

def _apr_mechanical(K, tx_fn, rd_fn):
    units = _apr.parse_tx(pathlib.Path(HERE) / "april1678" / tx_fn)
    read_body = open(os.path.join(HERE, "april1678", rd_fn), encoding="utf-8").read().split("\n---\n", 1)[1]
    read_items = re.findall(r"\*([^*]+)\*", read_body)
    out = []
    for (lid, codes, suf), rword in zip(units, read_items):
        if rword.startswith("[") and rword.endswith("]"):
            out.append([(",".join(codes), None)])
        elif len(codes) == 1 and (not codes[0].isdigit() or int(codes[0]) >= 100):
            out.append([(codes[0] + (f"^{suf}" if suf else ""), _apr.decode_unit(K, codes, suf))])
        else:
            w = [(c, K[c]) for c in codes]
            if suf:
                w.append((f"^{suf}", suf))
            out.append(w)
    return out

def mechanical():
    K = _apr.load_key()
    return [
        ("1678-02-15", _feb_mechanical(K)),
        ("1678-04-16", _apr_mechanical(K, "1678-04-16_transcription.txt", "1678-04-16_reading.md")),
        ("1678-04-19", _apr_mechanical(K, "1678-04-19_transcription.txt", "1678-04-19_reading.md")),
    ]

def _clean_reading_items(items):
    out = []
    for w in items:
        if w.startswith("[") and w.endswith("]"):
            out.append("#")
        elif "[" in w:
            out.append("#")
        else:
            out.append(w)
    return " ".join(out)

def reading():
    feb_body = open(os.path.join(HERE, "reading_nl.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    feb_items = re.findall(r"\*([^*]+)\*", feb_body)
    # In reading_nl.md, "kond[e]" and "[den Con: van Vrankr:]" are the two holes
    feb_toks = []
    for seg in feb_items:
        for m in re.finditer(r"\[[^\]]*\]|\S*\[\S*|\S+", seg):
            tok = m.group(0)
            if "[" in tok:
                feb_toks.append("#")
            else:
                feb_toks.append(tok)
    apr16_body = open(os.path.join(HERE, "april1678", "1678-04-16_reading.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    apr19_body = open(os.path.join(HERE, "april1678", "1678-04-19_reading.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    return {
        "1678-02-15": " ".join(feb_toks),
        "1678-04-16": _clean_reading_items(re.findall(r"\*([^*]+)\*", apr16_body)),
        "1678-04-19": _clean_reading_items(re.findall(r"\*([^*]+)\*", apr19_body)),
    }

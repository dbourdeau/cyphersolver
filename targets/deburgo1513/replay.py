"""Key replay for deburgo1513: HHStA RK Maximiliana 32-2-6, view 16 (2 Aug 1514, L1-L15)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

DIVIDED = False
POLYPHONY = {
    "xx": ["per", "pu"],
    "l": ["cri", "cre"],
    "hb": ["pa", "po"],
    "v": ["ha", "h", "ro", "ri"],
    "vb": ["ro", "ri"],
    "a": ["ce", "e"],
    "Dfl": ["c", "ct"],
    "yo": ["ro", "r"],
}
SOURCES = {
    "key": "key_fol385r.tsv",
    "transcription": "transcription/32-2-6_view16_fol385r.txt",
    "reading": "reading_32-2-6_view16.md",
}


def _load_key():
    k = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as f:
        f.readline()
        for line in f:
            if not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            k[p[0]] = "" if p[2].strip() == "-" else p[2].strip()
    return k


def mechanical():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            toks = re.findall(r"/[^/]+/|\?\([^)]+\)|~~|\S+", s)
            lbl = toks[0].rstrip(":")
            word = []
            words = []
            for tok in toks[1:]:
                if tok in ("|", "."):
                    continue
                if tok.startswith("^"):
                    tok = tok[1:]
                if tok.startswith("/") and tok.endswith("/"):
                    if word:
                        words.append(word)
                        word = []
                    for cw in tok.strip("/").split():
                        words.append([(None, cw)])
                elif tok.startswith("?(") or tok == "~~":
                    word.append((tok, None))
                else:
                    v = key.get(tok, None)
                    if v == "":
                        continue
                    word.append((tok, v))
            if word:
                words.append(word)
            out.append((lbl, words))
    return out


def reading():
    res = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^- \*\*([A-Za-z0-9_]+):\*\*\s*(.+)$", line.strip())
            if not m:
                continue
            lbl, txt = m.group(1), m.group(2)
            txt = txt.replace("`", "").replace("/", "")
            txt = re.sub(r"[-=]\s*$", "", txt)
            txt = re.sub(r"^\s*[-=]", "", txt)
            res[lbl] = txt.strip()
    return res

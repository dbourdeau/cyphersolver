"""Adapter for docs/_replay.py: Franziska Braun -> Fritz Salmen Fredenbaum postcard (Catalogue #7178)."""
import gzip
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
DIVIDED = True
POLYPHONY = {"9": ["i", "j"]}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
FORCE_SEG = {'211592513': ['2', '11', '5', '9', '2', '5', '13'], '13138129191917': ['13', '1', '3', '8', '12', '9', '19', '19', '1', '7'], '211417259': ['21', '14', '17', '2', '5', '9']}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            code, val = line.split("\t", 1)
            key[code.strip()] = val.strip()
    return key


def _load_lex():
    lex = {w: 800 for w in ('lieber', 'fritz', 'muss', 'heute', 'im', 'geschäft', 'bleiben', 'darf', 'erst', 'um', 'tisch', 'habe', 'dann', 'aber', 'den', 'ganzen', 'nachmittag', 'frei', 'wir', 'warten', 'zu', 'hause', 'bis', 'du', 'kommst', 'das', 'gute', 'mädchen', 'geht', 'mit', 'uns', 'komme', 'an', 'unserm', 'vorbei', 'viele', 'grüsse', 'und', 'küsse', 'fränz')}
    p = os.path.join(REPO, "lang", "lexicons", "de.json.gz")
    if os.path.isfile(p):
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            for k, v in json.load(fh).items():
                if v > lex.get(k, 0):
                    lex[k] = v
    return lex


def _segment_group(raw, key, lex):
    if raw == "[...]":
        return ["?"], "[...]"
    s = re.sub(r"[^0-9\u0308]", "", raw)
    if not s:
        return [], ""
    if s in FORCE_SEG:
        toks = FORCE_SEG[s]
        w = "".join(key.get(t, "?") for t in toks)
        return toks, w
    n = len(s)
    memo = {}
    def dfs(i):
        if i == n:
            return [([], "")]
        if i in memo:
            return memo[i]
        res = []
        for L in (3, 2, 1):
            if i + L <= n:
                tok = s[i:i+L]
                if tok in key:
                    base_ch = key[tok]
                    variants = ["i", "j"] if tok == "9" else [base_ch]
                    for sub_toks, sub_w in dfs(i + L):
                        for ch in variants:
                            res.append(([tok] + sub_toks, ch + sub_w))
        memo[i] = res
        return res
    cands = dfs(0)
    if not cands:
        return [s], "?"
    def score(item):
        toks, w = item
        wn = w.replace("ä", "a").replace("ö", "o").replace("ü", "u")
        sc = lex.get(w, 0) * 20 + lex.get(wn, 0) * 2 + (1 if len(w) == 1 and w in ("o", "d", "i", "l") else 0)
        return (sc, -len(toks))
    cands.sort(key=score, reverse=True)
    return cands[0]


def cipher_lines():
    key = _load_key()
    lex = _load_lex()
    lines = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                _, line = line.split(":", 1)
            groups = []
            for raw in line.strip().split():
                toks, _ = _segment_group(raw, key, lex)
                if toks:
                    groups.append(toks)
            if groups:
                lines.append(groups)
    return lines


def literal_lines():
    key = _load_key()
    lex = _load_lex()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                _, line = line.split(":", 1)
            words = []
            for raw in line.strip().split():
                _, w = _segment_group(raw, key, lex)
                if w:
                    words.append(w)
            if words:
                out.append(" ".join(words))
    return out


def reading_lines():
    lines = []
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s.startswith("# @"):
                _, body = s.split(":", 1)
                lines.append(body.strip())
    return lines


def replay():
    return cipher_lines(), _load_key(), reading_lines()




def mechanical():
    key = _load_key()
    lex = _load_lex()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                words = []
                for raw in rest.strip().split():
                    if raw == "[...]":
                        words.append([("?", None)])
                    else:
                        toks, _ = _segment_group(raw, key, lex)
                        if toks:
                            words.append([(t, key.get(t)) for t in toks])
                out.append((lbl.strip(), words))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out


if __name__ == "__main__":
    for ln in literal_lines():
        print(ln)

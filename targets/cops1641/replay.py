"""Adapter for docs/_replay.py for targets/cops1641."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _dec
sys.path.remove(HERE)

DIVIDED = True
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading_nl.md"}

def mechanical():
    shifts, codes = _dec.load_key()
    rows = _dec.parse_tx()
    body = open(os.path.join(HERE, "reading_nl.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    ritems = re.findall(r"\*([^*]+)\*", body)
    words = []
    for (lid, ind, ct), rw in zip(rows, ritems):
        if rw.startswith("[") and rw.endswith("]"):
            words.append([(f"{ind}:{ct}", None)])
        elif ct in codes:
            words.append([(ct, codes[ct])])
        else:
            sh = shifts[ind]
            words.append([(f"{ind}:{ch}", _dec.ALPH[(_dec.ALPH.index(ch) - sh) % 24]) for ch in ct])
    return [("1641-11-11", words)]

def reading():
    body = open(os.path.join(HERE, "reading_nl.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    items = re.findall(r"\*([^*]+)\*", body)
    return {"1641-11-11": " ".join("#" if (w.startswith("[") and w.endswith("]")) else w for w in items)}

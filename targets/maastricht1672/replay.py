"""Adapter for docs/_replay.py for maastricht1672."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)

DIVIDED = True
SOURCES = {"key": ["key.tsv"], "transcription": ["transcription.txt"], "reading": ["reading_nl.md"]}

def mechanical():
    alph, codes = _d.load_key()
    rd = open(os.path.join(HERE, "reading_nl.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    rwords = re.findall(r"\*([^*]+)\*", rd)
    rows = []
    cur_set = None
    for ln in open(os.path.join(HERE, "transcription.txt"), encoding="utf-8").read().splitlines():
        if not ln.strip() or ln.startswith("#"): continue
        lid, nset, tok, note = (ln.split("\t") + ["", "", "", ""])[:4]
        if nset: cur_set = nset
        rows.append((cur_set, tok))
    out = []
    for (aset, tok), rw in zip(rows, rwords):
        if rw.startswith("[") and rw.endswith("]"):
            out.append([(tok, None)])
        elif tok.isdigit() and int(tok) >= 100:
            out.append([(tok, codes[tok])])
        else:
            s = alph.index(aset.lower().replace("v", "u").replace("j", "i"))
            w = []
            for p in tok.split(","):
                if p.isalpha():
                    w.append((p, p.lower().replace("v", "u").replace("j", "i")))
                else:
                    n = int(p)
                    w.append((f"{aset}:{n}", alph[(s + (n - 25)) % 24]))
            out.append(w)
    return [("1672-05-19", out)]

def reading():
    rd = open(os.path.join(HERE, "reading_nl.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    rwords = re.findall(r"\*([^*]+)\*", rd)
    return {"1672-05-19": " ".join("#" if (w.startswith("[") and w.endswith("]")) else w for w in rwords)}

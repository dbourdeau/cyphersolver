"""Score every four-row table published for the Obregón correspondence of 1916 on the whole of 5771, with the same
Libro Rojo model as fit.py, and print the literal of the first run under each.

    python3 targets/calles1916/known_tables.py [path to the Libro Rojo text]    -> known_tables.json

Tables: BZBK and QJSV (impossiblebearclaw, PRs #1857 and #1845); UTLH, ZFLH, JKGM, CEED, RBHD (PR #1861); OHQT, RDTU,
COEN, DTOR (PR #1883); LFVC, the table of Obregón's telegram to Calles of the same day (5774); ZZZR for comparison.
"""
import csv, hashlib, json, math, re, sys, unicodedata
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay  # noqa: E402

TABLES = {"BZBK": "PR #1857", "QJSV": "PR #1845", "UTLH": "PR #1861", "ZFLH": "PR #1861", "JKGM": "PR #1861",
          "CEED": "PR #1861", "RBHD": "PR #1861", "OHQT": "PR #1883", "RDTU": "PR #1883", "COEN": "PR #1883",
          "DTOR": "PR #1883", "LFVC": "5774 (Obregón to Calles, 10 May 1916)", "ZZZR": "this folder"}
with (HERE / "sources.tsv").open(encoding="utf-8", newline="") as f:
    src = next(r for r in csv.DictReader(f, delimiter="\t") if r["name"] == "libro_rojo_ia.txt")
path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / src["name"]
raw = path.read_bytes()
assert hashlib.sha256(raw).hexdigest() == src["sha256"], "Libro Rojo text differs from sources.tsv (run fit.py first)"
s = unicodedata.normalize("NFD", raw.decode("utf-8", "replace").lower())
corpus = re.sub(r"[^a-z]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))
ci = np.frombuffer(corpus.encode(), dtype=np.uint8) - 97
idx = ((ci[:-3].astype(np.int64) * 26 + ci[1:-2]) * 26 + ci[2:-1]) * 26 + ci[3:]
cnt = np.bincount(idx, minlength=26 ** 4).astype(np.float64)
LP = np.where(cnt > 0, np.log10(np.maximum(cnt, 1) / cnt.sum()), math.log10(0.01 / cnt.sum()))


def lit(run, heads):
    out = ""
    for g in run:
        n = int(g) or 100
        b, o = divmod(n - 1, 26)
        out += chr(97 + (ord(heads[b]) - 65 + o) % 26)
    return out


res = {}
for heads, where in TABLES.items():
    tot = n4 = 0
    lits = [lit(r, heads) for r in replay.runs()]
    for L in lits:
        a = [ord(c) - 97 for c in L]
        for i in range(len(a) - 3):
            tot += LP[((a[i] * 26 + a[i + 1]) * 26 + a[i + 2]) * 26 + a[i + 3]]
            n4 += 1
    res[heads] = {"source": where, "score": round(tot / n4, 4), "run1": lits[0]}
(HERE / "known_tables.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
for k, v in sorted(res.items(), key=lambda kv: -kv[1]["score"]):
    print(f"{k} {v['score']:>8} {v['run1']}  ({v['source']})")

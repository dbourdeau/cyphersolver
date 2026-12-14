"""Zeichen-n-Gramm-Modell (n=5, Kneser-Ney-ähnliche Interpolation, einfach) aus dem Klartext der Kurtz-Edition.

Korpus: alle TEI-Dateien unter tei/ und den 75 Objekten der Vorkarte (Briefkörper ohne Chiffrestellen und ohne
editorische Anmerkungen), normalisiert auf das Alphabet der Chiffre: a-z ohne Unterscheidung u/v, i/j, Umlaute auf
Grundvokal, ß -> ss, Wortgrenze ' '. Ausgabe: daten/lm5.json
"""
import glob, json, math, re, pathlib
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
N = 5
files = set(glob.glob(str(ROOT / "tei" / "*.xml")))
files |= set(glob.glob(str(ROOT / "tei_corpus" / "*.xml")))


def norm(t):
    t = t.lower()
    for a, b in [("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss"), ("v", "u"), ("j", "i"), ("ÿ", "y")]:
        t = t.replace(a, b)
    t = re.sub(r"[^a-z]+", " ", t)
    return re.sub(r" +", " ", t).strip()


def korpus():
    seen = set(); out = []
    for f in sorted(files):
        name = pathlib.Path(f).name.replace("o:kuse.l.hbg.", "").replace("o:kuse.", "")
        if name in seen:
            continue
        seen.add(name)
        t = open(f, encoding="utf8").read()
        if "<body" not in t:
            continue
        b = t.split("<body", 1)[1]
        b = re.sub(r"<note.*?</note>", " ", b, flags=re.S)
        b = re.sub(r"<seg rend=\"encrypted\">.*?</seg>", " ", b, flags=re.S)
        b = re.sub(r"<lb[^>]*break=\"no\"[^>]*/>", "", b)
        b = re.sub(r"<[^>]+>", " ", b).replace("[chiffre]", " ")
        out.append(norm(b))
    return " ".join(out)


class LM:
    def __init__(self, d):
        self.c = {int(k): Counter(v) for k, v in d["c"].items()}
        self.ctx = {int(k): Counter(v) for k, v in d["ctx"].items()}
        self.typ = {int(k): Counter(v) for k, v in d["typ"].items()}
        self.V = 27

    def p(self, h, ch):
        pr = 1 / self.V
        for k in range(1, N):
            hh = h[-(k - 1):] if k > 1 else ""
            if k > 1 and len(h) < k - 1:
                break
            g = hh + ch
            cc = self.ctx[k].get(hh, 0)
            if cc == 0:
                continue
            lam = cc / (cc + 3 * self.typ[k].get(hh, 0))
            pr = lam * self.c[k].get(g, 0) / cc + (1 - lam) * pr
        return pr

    def score(self, s):
        s = " " + s + " "
        return sum(math.log(self.p(s[max(0, i - N + 1):i], s[i])) for i in range(1, len(s)))


def baue():
    k = korpus()
    c = {}; ctx = {}; typ = {}
    for n in range(1, N):
        cn = Counter(k[i:i + n] for i in range(len(k) - n + 1))
        c[n] = cn
        cx = Counter(); ty = Counter()
        for g, v in cn.items():
            cx[g[:-1]] += v; ty[g[:-1]] += 1
        ctx[n] = cx; typ[n] = ty
    json.dump({"c": c, "ctx": ctx, "typ": typ, "laenge": len(k)}, open(ROOT / "daten" / "lm5.json", "w"))
    return len(k)


def lade():
    return LM(json.load(open(ROOT / "daten" / "lm5.json")))


if __name__ == "__main__":
    n = baue(); lm = lade()
    print("Korpuszeichen", n)
    for s in ["der grosse uisier", "dre gorsse uisier", "etwan darauss entstehen mocht", "xqzt kpw rrrr"]:
        print(s, round(lm.score(s) / len(s), 3))

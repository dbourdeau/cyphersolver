"""Ohne Paralleltext: Lösung der zweiten Chiffre (Brief an Michael Adolf von Althan, Ofen, 8.10.1624, Stellen 1-3).

Die blinde Abschrift (Lane D_fehlend_x) zeigt einen eigenen Zeichenvorrat (25 Typen auf 1.035 Zeichen). Annahme:
Substitution, je Zeichen ein Buchstabe (mehrere Zeichen dürfen denselben Buchstaben tragen). Blender sind ausgeschlossen, weil das Löschen von Zeichen die Zielfunktion entarten lässt (Probelauf mit Blendern: Texte aus lauter i).
Verfahren: simuliertes Abkühlen über die Zuordnung Zeichen -> Buchstabe/Blender. Zielfunktion: 6-Gramm-Modell ohne
Wortgrenzen aus dem Klartext der Kurtz-Edition (alle TEI-Briefkörper, normalisiert wie die Chiffre: u=v, i=j, Umlaut =
Grundvokal). 40 Neustarts, beste Lösung und Stabilität je Zeichen über die zehn besten Läufe.
Ausgabe: daten/althan_loesung.json, Text auf stdout.
Aufruf: python3 10_althan_sa.py <lanebasis>
"""
import json, math, random, re, sys, pathlib, importlib.util
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent


def mod(name, f):
    s = importlib.util.spec_from_file_location(name, ROOT / "code" / f); m = importlib.util.module_from_spec(s)
    argv = sys.argv; sys.argv = sys.argv[:1]; s.loader.exec_module(m); sys.argv = argv; return m


bt = mod("bt", "05_schluessel_blindtest.py"); lmm = mod("lmm", "06_sprachmodell.py")
LB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else bt.LB
N = 6
korpus = lmm.korpus().replace(" ", "")
cnt = [Counter(korpus[i:i + n] for i in range(len(korpus) - n + 1)) for n in range(N + 1)]
ALPH = "abcdefghiklmnopqrstuwxz"


def logp_table():
    # einfache interpolierte Wahrscheinlichkeit, als Cache
    cache = {}

    def lp(h, c):
        key = (h, c)
        if key in cache:
            return cache[key]
        p = 1 / 26
        for n in range(1, N + 1):
            hh = h[len(h) - (n - 1):] if n > 1 else ""
            if len(hh) != n - 1:
                break
            den = cnt[n - 1][hh] if n > 1 else len(korpus)
            if den == 0:
                break
            lam = den / (den + 2.0)
            p = lam * cnt[n][hh + c] / den + (1 - lam) * p
        v = math.log(p); cache[key] = v; return v
    return lp


lp = logp_table()


def score(text):
    return sum(lp(text[max(0, i - N + 1):i], text[i]) for i in range(len(text)))


LANE = sys.argv[3] if len(sys.argv) > 3 else "D_fehlend_x"
bl = bt.lies_blind(LB / LANE / "abschrift.txt")
stellen = []
for k in sorted(bl):
    if k[0] == "16241008a":
        stellen.append([x for typ, x in bt.tokens(bl[k]["chif"]) if typ == "ID"])
syms = sorted({x for s in stellen for x in s})
freq = Counter(x for s in stellen for x in s)


def decode(m):
    return ["".join(m[x] for x in s) for s in stellen]


def total(m):
    return sum(score(t) for t in decode(m))


def anneal(seed, iters=12000):
    rnd = random.Random(seed)
    # Start: Häufigkeitsrang gegen Buchstabenrang
    lf = [c for c, _ in Counter(korpus).most_common()]
    m = {s: lf[i % len(lf)] for i, (s, _) in enumerate(freq.most_common())}
    for s in syms:
        if rnd.random() < 0.3:
            m[s] = rnd.choice(ALPH)
    cur = total(m); best = (cur, dict(m))
    T0 = 30.0
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.05
        s = rnd.choice(syms)
        old = m[s]
        new = rnd.choice(ALPH)
        if new == old:
            continue
        m[s] = new
        sc = total(m)
        if sc >= cur or rnd.random() < math.exp((sc - cur) / T):
            cur = sc
            if sc > best[0]:
                best = (sc, dict(m))
        else:
            m[s] = old
    return best


if __name__ == "__main__":
    print("Zeichen", sum(freq.values()), "Typen", len(syms))
    ic = sum(v * (v - 1) for v in freq.values()) / (sum(freq.values()) * (sum(freq.values()) - 1))
    print("Koinzidenzindex", round(ic, 4), "(Deutsch Klartext ~0,076, Gleichverteilung 25 Typen 0,04)")
    res = []
    for seed in range(int(sys.argv[2]) if len(sys.argv) > 2 else 24):
        sc, m = anneal(seed)
        res.append((sc, m)); print(seed, round(sc, 1), decode(m)[0][:90], flush=True)
    res.sort(key=lambda r: -r[0])
    best = res[0][1]
    stab = {s: sum(1 for _, m in res[:10] if m[s] == best[s]) / 10 for s in syms}
    out = {"score": res[0][0], "zuordnung": best, "stabilitaet_top10": stab, "text": decode(best),
           "freq": dict(freq)}
    json.dump(out, open(ROOT / "daten" / f"althan_loesung_{LANE}.json", "w"), ensure_ascii=False, indent=1)
    for s in sorted(syms, key=lambda s: -freq[s]):
        print(f"{s:16s} {freq[s]:4d} -> {best[s] or '-':2s} stabil {stab[s]:.1f}")
    for t in decode(best):
        print(t)

"""Brief an Althan (16241008a) erneut lösen, ohne dass der Parallelbrief an den Kaiser vom selben Tag (16241008) oder
der Klartext des Althan-Briefs selbst im Sprachmodell steht.

Gleiches Verfahren wie code/10_althan_sa.py (simuliertes Abkühlen, 6-Gramm-Modell, 12.000 Schritte, 40 Neustarts),
nur mit dem Korpus ohne diese beiden Briefe. Ohne diese Briefe entartet die Zielfunktion: Ein Text aus lauter i
schlägt den echten Text, weil der Korpus römische Zahlen wie „uiii ix“ enthält. Deshalb gilt hier eine Obergrenze von
MAXJE = 4 Zeichen je Buchstabe (das System hat 27 Zeichen für rund 23 Buchstaben; die bisherige Lösung braucht höchstens
4 Zeichen für e). Ohne Obergrenze: Aufruf mit MAXJE=99. Verglichen wird der Text des besten Laufs mit der bisherigen Lösung
(daten/althan_loesung.json) und die Zuordnung je Zeichen.
Ausgabe: daten/althan_ohne_parallelbrief.json und Text auf stdout.
Aufruf: python3 15_althan_ohne_parallelbrief.py [neustarts]
"""
import json, math, random, sys, pathlib, importlib.util
from collections import Counter
from multiprocessing import Pool

ROOT = pathlib.Path(__file__).resolve().parent.parent


def mod(name, f):
    s = importlib.util.spec_from_file_location(name, ROOT / "code" / f); m = importlib.util.module_from_spec(s)
    argv = sys.argv; sys.argv = sys.argv[:1]; s.loader.exec_module(m); sys.argv = argv; return m


kt = mod("kt", "14_althan_kontrolle.py")
bt = mod("bt", "05_schluessel_blindtest.py")
ALPH = kt.ALPH; N = kt.N
WEG = ["16241008", "16241008a"]
import os
MAXJE = int(os.environ.get("MAXJE", "4"))


def korpus():
    k = kt.lmm.korpus()
    for w in WEG:
        t = kt.brieftext(w)
        assert t in k, w
        k = k.replace(t, " ")
    return k.replace(" ", "")


bl = bt.lies_blind(bt.LB / "D_fehlend_x" / "abschrift.txt")
STELLEN = [[x for typ, x in bt.tokens(bl[k]["chif"]) if typ == "ID"] for k in sorted(bl) if k[0] == "16241008a"]


def lauf(seed, iters=12000):
    kor = korpus(); lp = kt.modell(kor)
    syms = sorted({x for s in STELLEN for x in s}); freq = Counter(x for s in STELLEN for x in s)

    def score(text):
        return sum(lp(text[max(0, i - N + 1):i], text[i]) for i in range(len(text)))

    def total(m):
        return sum(score("".join(m[x] for x in s)) for s in STELLEN)

    rnd = random.Random(seed)
    lf = [c for c, _ in Counter(kor).most_common()]
    m = {s: lf[i % len(lf)] for i, (s, _) in enumerate(freq.most_common())}
    for s in syms:
        if rnd.random() < 0.3:
            m[s] = rnd.choice(ALPH)
    while max(Counter(m.values()).values()) > MAXJE:
        c, _ = Counter(m.values()).most_common(1)[0]
        s = rnd.choice([x for x in syms if m[x] == c]); m[s] = rnd.choice(ALPH)
    cur = total(m); best = (cur, dict(m)); T0 = 30.0
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.05
        s = rnd.choice(syms); old = m[s]; new = rnd.choice(ALPH)
        if new == old or sum(1 for v in m.values() if v == new) >= MAXJE:
            continue
        m[s] = new; sc = total(m)
        if sc >= cur or rnd.random() < math.exp((sc - cur) / T):
            cur = sc
            if sc > best[0]:
                best = (sc, dict(m))
        else:
            m[s] = old
    return best


def lev(a, b):
    p = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        c = [i]
        for j, cb in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (ca != cb)))
        p = c
    return p[-1]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    with Pool(16) as p:
        res = p.map(lauf, range(n))
    res.sort(key=lambda r: -r[0])
    sc, best = res[0]
    text = "".join(best[x] for s in STELLEN for x in s)
    alt = json.load(open(ROOT / "daten" / "althan_loesung.json"))
    alt_text = "".join(alt["text"])
    e = lev(text, alt_text)
    gleich = sorted(s for s in best if alt["zuordnung"].get(s) == best[s])
    out = {"korpus_ohne": WEG, "max_zeichen_je_buchstabe": MAXJE, "neustarts": n, "bester_score": round(sc, 1), "zuordnung": best,
           "uebereinstimmung_text_mit_bisheriger_loesung": round(1 - e / max(len(text), len(alt_text)), 4),
           "zeichen_gleich_zugeordnet": len(gleich), "zeichen_gesamt": len(best), "text": text}
    json.dump(out, open(ROOT / "daten" / "althan_ohne_parallelbrief.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ("zuordnung", "text")}, ensure_ascii=False))
    print(text[:400])

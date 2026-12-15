"""Kontrollprobe für den Löser des zweiten Zeichensystems (code/10_althan_sa.py).

Frage: Löst dasselbe Verfahren (simuliertes Abkühlen, 6-Gramm-Modell aus dem Editionsklartext, 12.000 Schritte je Lauf,
40 Neustarts, Auswahl des besten Laufs nach Log-Likelihood) einen selbst verschlüsselten Kurtz-Text gleicher Länge und
gleicher Bauart, wenn der Kontrollbrief NICHT im Sprachmodell steht?

Bauart wie beim Brief an Althan: 1.035 Zeichen in drei Stücken (Längen wie die drei Stellen), Ersetzung ohne Blender,
27 Zeichentypen (23 Buchstaben, dazu je ein zweites Zeichen für e, n, i und r). Zufällige Zuordnung mit festem Seed.
Gemessen wird der Anteil richtig entschlüsselter Buchstaben (Grundalphabet der Chiffre: u=v, i=j, Umlaut = Grundvokal).
Ausgabe: daten/althan_kontrolle.json und Text auf stdout.
Aufruf: python3 14_althan_kontrolle.py [neustarts]
"""
import json, math, random, re, sys, pathlib, importlib.util
from collections import Counter
from multiprocessing import Pool

ROOT = pathlib.Path(__file__).resolve().parent.parent
N = 6
ALPH = "abcdefghiklmnopqrstuwxz"
LAENGEN = [514, 127, 394]  # Länge der drei Althan-Stellen in der Abschrift D_fehlend_x (zusammen 1.035)
KONTROLLEN = ["16230924", "16240318", "16240525"]


def mod(name, f):
    s = importlib.util.spec_from_file_location(name, ROOT / "code" / f); m = importlib.util.module_from_spec(s)
    argv = sys.argv; sys.argv = sys.argv[:1]; s.loader.exec_module(m); sys.argv = argv; return m


lmm = mod("lmm", "06_sprachmodell.py")


def brieftext(name):
    t = open(ROOT / "tei" / f"{name}.xml", encoding="utf8").read()
    b = t.split("<body", 1)[1]
    b = re.sub(r"<note.*?</note>", " ", b, flags=re.S)
    b = re.sub(r"<seg rend=\"encrypted\">.*?</seg>", " ", b, flags=re.S)
    b = re.sub(r"<lb[^>]*break=\"no\"[^>]*/>", "", b)
    b = re.sub(r"<[^>]+>", " ", b).replace("[chiffre]", " ")
    return lmm.norm(b)


def korpus_ohne(name):
    weg = brieftext(name)
    k = lmm.korpus()
    assert weg in k, name
    return k.replace(weg, " ").replace(" ", "")


def modell(korpus):
    cnt = [Counter(korpus[i:i + n] for i in range(len(korpus) - n + 1)) for n in range(N + 1)]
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


def verschluessle(klar, seed):
    rnd = random.Random(seed)
    zeichen = [f"S{i:02d}" for i in range(27)]
    rnd.shuffle(zeichen)
    werte = list(ALPH) + ["e", "n", "i", "r"]
    zu = {}
    for z, w in zip(zeichen, werte):
        zu.setdefault(w, []).append(z)
    stuecke, pos = [], 0
    for L in LAENGEN:
        stuecke.append([rnd.choice(zu[c]) for c in klar[pos:pos + L]]); pos += L
    wahr = {z: w for w, zs in zu.items() for z in zs}
    return stuecke, wahr


def laufe(args):
    name, seed, iters = args
    korpus = korpus_ohne(name)
    lp = modell(korpus)
    klar = "".join(c for c in brieftext(name) if c in ALPH)[:sum(LAENGEN)]
    stellen, wahr = verschluessle(klar, 1000 + KONTROLLEN.index(name))
    syms = sorted({x for s in stellen for x in s}); freq = Counter(x for s in stellen for x in s)

    def score(text):
        return sum(lp(text[max(0, i - N + 1):i], text[i]) for i in range(len(text)))

    def total(m):
        return sum(score("".join(m[x] for x in s)) for s in stellen)

    rnd = random.Random(seed)
    lf = [c for c, _ in Counter(korpus).most_common()]
    m = {s: lf[i % len(lf)] for i, (s, _) in enumerate(freq.most_common())}
    for s in syms:
        if rnd.random() < 0.3:
            m[s] = rnd.choice(ALPH)
    cur = total(m); best = (cur, dict(m)); T0 = 30.0
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.05
        s = rnd.choice(syms); old = m[s]; new = rnd.choice(ALPH)
        if new == old:
            continue
        m[s] = new; sc = total(m)
        if sc >= cur or rnd.random() < math.exp((sc - cur) / T):
            cur = sc
            if sc > best[0]:
                best = (sc, dict(m))
        else:
            m[s] = old
    sc, bm = best
    alle = [x for s in stellen for x in s]
    genau = sum(bm[x] == wahr[x] for x in alle) / len(alle)
    text = "".join(bm[x] for x in alle)
    return name, seed, sc, genau, text[:120], klar[:120]


if __name__ == "__main__":
    neustarts = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    jobs = [(n, s, 12000) for n in KONTROLLEN for s in range(neustarts)]
    with Pool(min(16, len(jobs))) as p:
        res = p.map(laufe, jobs)
    out = {}
    for n in KONTROLLEN:
        rr = sorted([r for r in res if r[0] == n], key=lambda r: -r[2])
        best = rr[0]
        out[n] = {"neustarts": len(rr), "bester_lauf_seed": best[1], "bester_score": round(best[2], 1),
                  "genauigkeit_bester_lauf": round(best[3], 4),
                  "laeufe_ueber_90_prozent": sum(r[3] >= 0.9 for r in rr),
                  "median_genauigkeit": round(sorted(r[3] for r in rr)[len(rr) // 2], 4),
                  "entschluesselt_anfang": best[4], "klartext_anfang": best[5]}
        print(n, json.dumps(out[n], ensure_ascii=False))
    json.dump(out, open(ROOT / "daten" / "althan_kontrolle.json", "w"), ensure_ascii=False, indent=1)

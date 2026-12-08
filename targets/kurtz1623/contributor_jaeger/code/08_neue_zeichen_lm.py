"""Ordnet in den blinden Abschriften neu gefundenen Zeichen (IDs [NEU_*]) per Sprachmodell einen Wert zu.

Verfahren: Für jede Kombination (Lane, NEU-ID) werden alle Belege gesammelt. Hill-Climbing über die Werte aller
NEU-IDs einer Lane gleichzeitig (Kandidaten: 24 Buchstaben, Blender, Doppelbuchstaben ss/mm/nn/ll/tt), Zielfunktion
ist die Summe der Log-Wahrscheinlichkeiten der entschlüsselten Stellen unter dem 5-Gramm-Modell (code/06), ohne
Wortgrenzen. Mehrere Neustarts. Abstand zum zweitbesten Wert je ID (Delta Log-Likelihood) dient als Sicherheitsmaß.
Ausgabe: daten/neue_zeichen_werte.json, Tabelle auf stdout.
Aufruf: python3 08_neue_zeichen_lm.py <lanebasis>
"""
import json, random, re, sys, pathlib, importlib.util
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent


def mod(name, f):
    s = importlib.util.spec_from_file_location(name, ROOT / "code" / f); m = importlib.util.module_from_spec(s)
    argv = sys.argv; sys.argv = sys.argv[:1]; s.loader.exec_module(m); sys.argv = argv; return m


bt = mod("bt", "05_schluessel_blindtest.py"); lmm = mod("lmm", "06_sprachmodell.py")
LB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else bt.LB
lm = lmm.lade()
key, _ = bt.schluessel(bt.lies_A())
KAND = list("abcdefghiklmnoprstuwxz") + ["-", "ss", "mm", "nn", "ll", "tt", "ch"]


def stream(toks, k):
    s = []
    for t, x in toks:
        if t == "KLAR":
            s.append(" "); continue
        v = k.get(x)
        if v is None or v == "-" or v.startswith("{"):
            s.append(" " if v is not None else "")
            continue
        s.append(v)
    t = "".join(s)
    t = t.replace("ü", "u").replace("ö", "o").replace("ä", "a").replace("v", "u").replace("j", "i").replace("y", "i")
    return re.sub(r" +", " ", t).strip()


def score_lane(stellen, k):
    # Wortgrenzen unbekannt -> Text ohne Leerzeichen bewerten
    return sum(lm.score(stream(t, k).replace(" ", "")) for t in stellen)


res = {}
for lane in sorted(p.name for p in LB.iterdir() if p.is_dir()):
    bl = bt.lies_blind(LB / lane / "abschrift.txt")
    stellen = [bt.tokens(v["chif"]) for v in bl.values()]
    neu = sorted({x for t in stellen for typ, x in t if typ == "ID" and x not in key})
    if not neu:
        continue
    best_k, best_s = None, -1e18
    for start in range(6):
        cur = {n: random.Random(start * 31 + i).choice(KAND) for i, n in enumerate(neu)}
        k = dict(key); k.update(cur); s = score_lane(stellen, k)
        verbessert = True
        while verbessert:
            verbessert = False
            for n in neu:
                for c in KAND:
                    if c == cur[n]:
                        continue
                    k2 = dict(k); k2[n] = c; s2 = score_lane(stellen, k2)
                    if s2 > s + 1e-9:
                        k, s, cur[n] = k2, s2, c; verbessert = True
        if s > best_s:
            best_s, best_k = s, dict(cur)
    # Sicherheit: Delta zum zweitbesten Wert je ID bei festgehaltenen anderen
    k = dict(key); k.update(best_k)
    for n in neu:
        sc = []
        for c in KAND:
            k2 = dict(k); k2[n] = c; sc.append((score_lane(stellen, k2), c))
        sc.sort(reverse=True)
        belege = sum(1 for t in stellen for typ, x in t if x == n)
        res[f"{lane}:{n}"] = dict(wert=sc[0][1], zweit=sc[1][1], delta=round(sc[0][0] - sc[1][0], 2), belege=belege)
        print(f"{lane:14s} {n:22s} -> {sc[0][1]:3s} (zweit {sc[1][1]:3s}, Delta {sc[0][0]-sc[1][0]:6.1f}, Belege {belege})", flush=True)
json.dump(res, open(ROOT / "daten" / "neue_zeichen_werte.json", "w"), ensure_ascii=False, indent=1)

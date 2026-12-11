"""Vergleich von Probe 1 mit 200 Kontrollschlüsseln (Cyphersolver-Konvention „shuffled keys“).

Jeder Kontrollschlüssel vertauscht die Werte des echten Schlüssels zufällig unter den Zeichen-IDs (gleiche
Wertverteilung, gleiche Blender- und Wortzeichenzahl). Gemessen wird wie in code/05: Zeichengenauigkeit über die
33 zurückgehaltenen Stellen (alle 27 vom 24.09.1623, Stellen 25 bis 30 vom 12.12.1623).
Ausgabe: daten/kontrollschluessel.json und stdout.
"""
import json, random, sys, pathlib, importlib.util

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.argv = sys.argv[:1]
s = importlib.util.spec_from_file_location("bt", ROOT / "code" / "05_schluessel_blindtest.py")
bt = importlib.util.module_from_spec(s); s.loader.exec_module(bt)

key, _ = bt.schluessel(bt.lies_A())
blind = {}
for lane in ["B_1212a", "B_1212b", "B_0924"]:
    blind.update(bt.lies_blind(bt.LB / lane / "abschrift.txt"))
proben = []
for (b, nr), r in bt.st.items():
    if r["status"] != "aufgeloest" or (b == "16231212" and int(nr) <= 24) or (b, nr) not in blind:
        continue
    proben.append((bt.tokens(blind[(b, nr)]["chif"]), r["aufloesung"]))


def messen(k):
    nb = sg = 0.0
    for toks, ref in proben:
        zg, wg, n, nw = bt.score(bt.entschluessle(toks, k), ref)
        nb += n; sg += zg * n
    return sg / nb


echt = messen(key)
rnd = random.Random(20261208)
ids = list(key); werte = [key[i] for i in ids]
kontrollen = []
for _ in range(200):
    w = werte[:]; rnd.shuffle(w)
    kontrollen.append(messen(dict(zip(ids, w))))
out = {"stellen": len(proben), "zeichengenauigkeit_echt": round(echt, 4),
       "kontrollen": 200, "bester_kontrollschluessel": round(max(kontrollen), 4),
       "mittel_kontrollschluessel": round(sum(kontrollen) / len(kontrollen), 4), "seed": 20261208}
json.dump(out, open(ROOT / "daten" / "kontrollschluessel.json", "w"), indent=1)
print(out)

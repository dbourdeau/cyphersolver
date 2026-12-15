"""Übereinstimmung der zwei unabhängigen Abschriften des Berichts vom 23.12.1623 nach der Entschlüsselung.

Grundlage: daten/lesung_roh2.json (Rohentschlüsselung der Abschriften x und y je Stelle, Schlüssel A plus Erweiterung
aus code/09). Maß: 1 minus Levenshtein-Abstand durch die Länge der längeren Fassung, über alle 42 Stellen summiert,
dazu die schwächste Stelle. Ausgabe: daten/doppelabschrift_1223.json und stdout.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def lev(a, b):
    p = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        c = [i]
        for j, cb in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (ca != cb)))
        p = c
    return p[-1]


d = json.load(open(ROOT / "daten" / "lesung_roh2.json"))
rows = []
for k, v in d.items():
    if k.startswith("16231223a/"):
        L = max(len(v["x"]), len(v["y"]), 1); e = lev(v["x"], v["y"])
        rows.append((k, L, e, round(1 - e / L, 4)))
N = sum(r[1] for r in rows); E = sum(r[2] for r in rows)
out = {"stellen": len(rows), "buchstaben": N, "abweichungen": E, "uebereinstimmung": round(1 - E / N, 4),
       "schwaechste_stelle": min(rows, key=lambda r: r[3])[0], "schwaechste_uebereinstimmung": min(r[3] for r in rows),
       "je_stelle": {r[0]: r[3] for r in rows}}
json.dump(out, open(ROOT / "daten" / "doppelabschrift_1223.json", "w"), indent=1)
print({k: v for k, v in out.items() if k != "je_stelle"})

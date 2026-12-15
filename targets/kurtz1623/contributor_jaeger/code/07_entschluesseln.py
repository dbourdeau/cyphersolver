"""Entschlüsselt die ungelesenen Stellen mit dem Schlüssel aus Abschrift A und vergleicht Doppelabschriften.

Eingaben: Lanes C_1223_*_x und *_y (zwei unabhängige Abschriften des Berichts vom 23.12.1623), D_0810, D_rest.
Ausgabe: daten/lesung_roh.json mit je Stelle: Rohentschlüsselung beider Abschriften, Zeichenübereinstimmung der
Abschriften (ID-Ebene, Levenshtein), unbekannte IDs.
Aufruf: python3 07_entschluesseln.py <lanebasis>
"""
import json, re, sys, pathlib, importlib.util

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("bt", ROOT / "code" / "05_schluessel_blindtest.py")
bt = importlib.util.module_from_spec(spec); sys.argv = sys.argv[:2]; spec.loader.exec_module(bt)
LB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else bt.LB

A = bt.lies_A()
key, _ = bt.schluessel(A)
st = json.load(open(ROOT / "daten" / "stellen.json"))


def lev_list(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


lesarten = {}
for lane in sorted(p.name for p in LB.iterdir() if p.is_dir() and p.name[0] in "CD"):
    var = lane.rsplit("_", 1)[1] if lane.startswith("C_") else "x"
    for k, v in bt.lies_blind(LB / lane / "abschrift.txt").items():
        lesarten.setdefault(k, {})[var] = v

out = []
for r in st:
    if r["status"] != "ungelesen":
        continue
    k = (r["brief"], str(r["nr"]))
    e = dict(brief=r["brief"], nr=r["nr"], seite=r["seite"], vor=r["kontext_vor"][-120:], nach=r.get("kontext_nach", "")[:120])
    for var, v in lesarten.get(k, {}).items():
        toks = bt.tokens(v["chif"])
        e[f"chif_{var}"] = v["chif"].strip(); e[f"notiz_{var}"] = v["notiz"]
        e[f"roh_{var}"] = bt.entschluessle(toks, key)
        e[f"unbekannt_{var}"] = sorted({x for t, x in toks if t == "ID" and x not in key})
        e[f"ids_{var}"] = [x for t, x in toks if t == "ID"]
    if "ids_x" in e and "ids_y" in e:
        a, b = e["ids_x"], e["ids_y"]
        e["abschrift_uebereinstimmung"] = round(1 - lev_list(a, b) / max(len(a), len(b), 1), 3)
    out.append(e)
json.dump(out, open(ROOT / "daten" / "lesung_roh.json", "w"), ensure_ascii=False, indent=1)
for e in out:
    print(f"{e['brief']}/{e['nr']} ü={e.get('abschrift_uebereinstimmung', '-')}")
    print("   x:", e.get("roh_x", "—")[:160]); 
    if "roh_y" in e:
        print("   y:", e["roh_y"][:160])
    if e.get("unbekannt_x") or e.get("unbekannt_y"):
        print("   unbekannt:", e.get("unbekannt_x"), e.get("unbekannt_y"))

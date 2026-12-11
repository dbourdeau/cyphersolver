"""Archivi Nazionali tree walker: list units of a fonds/series with digital objects.
usage: PYTHONUTF8=1 python walk.py <entitaId> <out.json> [maxdepth]
"""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sweep_2026-11_an_digitised"))
import an

def walk(eid, depth=0, maxdepth=6, out=None, path=()):
    out = [] if out is None else out
    try:
        nodes = json.loads(an.children(eid))["data"].get("nodi") or []
    except Exception as e:
        print("ERR", eid, e, file=sys.stderr); return out
    for n in nodes:
        rec = dict(id=n["id"], title=n["title"], type=n["type"], date=(n["data"].get("estremiCronologici") or [""])[0],
                   seg=(n["data"].get("segnatura") or [""])[0], dig=n["hasOggettiDigitali"],
                   desc_dig=n["hasDescendantsOggettiDigitali"], kids=n["hasChildren"], parent=eid)
        out.append(rec)
        if n["hasChildren"] and depth < maxdepth:
            walk(n["id"], depth + 1, maxdepth, out)
    return out

if __name__ == "__main__":
    eid, fn = sys.argv[1], sys.argv[2]
    md = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    r = walk(eid, 0, md)
    json.dump(r, open(fn, "w", encoding="utf8"), ensure_ascii=False, indent=0)
    print(len(r), "nodes;", sum(1 for x in r if x["dig"]), "digitised;", sum(1 for x in r if x["kids"]), "with kids")

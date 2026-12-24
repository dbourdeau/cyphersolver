"""python research/hunt_2026-12-23/check.py [lane ...]: gate + duplicate check of the staged records."""
import json, re, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "docs")); sys.stdout.reconfigure(encoding="utf-8")
import _check_catalogue as gate
read = lambda p: json.loads(p.read_text(encoding="utf8"))
norm = lambda t: re.sub(r"\W", "", str(t).casefold())
cat = read(ROOT / "catalogue.json")["entries"]
known = cat + read(ROOT / "research/leads.json")["leads"]
seen = {k: {norm(e[k]): e["id"] for e in known if e.get(k)} for k in ("title", "shelfmark")}
regions = {e.get("region") for e in cat}; periods = {e.get("period") for e in cat}
bad = 0; counts = Counter(); prose = Counter(); lanes = set(sys.argv[1:])
for f in sorted(HERE.glob("*/ready.json")):
    lane = f.parent.name
    for n, e in enumerate(read(f)):
        try: p = list(gate.entry_problems(dict(e, id=99999)))
        except Exception as x: p = [f"gate crashed: {x!r}"]
        for k in ("title", "shelfmark"):
            v = norm(e.get(k, ""))
            if not v: p.append("empty " + k)
            elif v in seen[k]: p.append(f"duplicate {k} of {seen[k][v]}")
            seen[k].setdefault(v, f"{lane}[{n}]")
        if e.get("region") not in regions: p.append(f"unknown region {e.get('region')!r}")
        if e.get("period") not in periods: p.append(f"unknown period {e.get('period')!r}")
        if not isinstance(e.get("year"), int) or e["year"] > 1950: p.append("year missing or after 1950")
        if not e.get("links"): p.append("no link")
        if not (e.get("vetting") or {}).get("searches"): p.append("no searches")
        prose[(lane, norm((e.get("vetting") or {}).get("prior_art", {}).get("literature", "")))] += 1
        counts[lane, ((e.get("vetting") or {}).get("seen") or {}).get("kind")] += 1
        if p and (not lanes or lane in lanes): bad += 1; print(lane, n, str(e.get("title"))[:70], "|", "; ".join(p))
for (lane, _), n in prose.items():
    if n > 5 and (not lanes or lane in lanes): print(f"warning: {lane}: one literature note repeated on {n} records")
print(dict(counts), sum(counts.values()), "staged;", bad, "with problems"); print("result:", "fail" if bad else "pass")

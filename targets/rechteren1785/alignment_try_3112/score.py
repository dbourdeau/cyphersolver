"""Frozen scoring of the five hold-out folds and of the unlinked run. usage: score.py RESDIR"""
import json, random, sys
from collections import Counter, defaultdict
from pathlib import Path
R = Path(sys.argv[1])
rows = []
for k in range(5):
    j = json.loads((R / f"hold{k}.json").read_text())
    by = defaultdict(list)
    for d, tk in j["tokens"].items():
        for t, s in zip(tk, j["seg"][d]): by[t].append(s)
    for i, t in j["masked"].items():
        w = Counter()
        for s in by[t]: w[s[0]] += s[1]
        v = w.most_common(1)[0][0]
        rows.append((t, int(i), v, max(s[1] for s in by[t] if s[0] == v), *j["seg"]["R1039"][int(i)][:2]))
def test(rows, name):
    n = len(rows); hit = sum(r[2] == r[4] for r in rows); rnd = random.Random(3112); c = []
    for _ in range(200):
        p = [r[4] for r in rows]; rnd.shuffle(p); c.append(sum(r[2] == q for r, q in zip(rows, p)))
    print(f"{name}: {hit}/{n}; controls mean {sum(c)/200:.2f} max {max(c)}")
test(rows, "A all masked"); test([r for r in rows if r[3] == 8 and r[5] == 8], "B unanimous on both sides"); 
for r in sorted(rows, key=lambda r: r[1]): print("  ", *r, "OK" if r[2] == r[4] else "")
j = json.loads((R / "unlinked.json").read_text()); val = defaultdict(lambda: defaultdict(Counter))
for d, tk in j["tokens"].items():
    for t, s in zip(tk, j["seg"][d]): val[t.split("|")[1]]["R1039" if d == "R1039" else "sib"][s[0]] += s[1]
sh = [(t, 0, v["R1039"].most_common(1)[0][0], 0, v["sib"].most_common(1)[0][0], 0) for t, v in val.items() if len(v) == 2]
test(sh, "C shared groups, documents aligned apart")


"""Second reader's test that the 91 catalogued colonial telegrams are in one code.

colonial_groups.txt: every code group of each telegram, transcribed from the scans by the second reader (? = doubtful).
1. coverage: share of a telegram's groups that have a value in keys.json, against 2,000 control keys in which every known
   number is moved by a random 1 to 40 (same number ranges, wrong entries).
2. overlap: groups of a telegram that also stand in another of the 91, against the same groups moved in the same way.
The ten telegrams with their own clear copy gave values to the key, so they are left out of the pooled coverage figure.
"""
import json, random, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; random.seed(1); N = 2000
sys.stdout.reconfigure(encoding="utf-8")
K = set(map(int, json.loads((H / "keys.json").read_text(encoding="utf8"))["colonial_1916_17"]))
T = {}
for l in (H / "colonial_groups.txt").read_text(encoding="utf8").splitlines():
    i, g = l.split("|"); T[int(i)] = [int(x) for x in g.split() if x.isdigit()]
OWN = {11664, 11665, 11667, 11670, 11674, 11677, 11678, 11679, 11682, 11727}
ids = [a for a in json.loads((H / "attach.json").read_text(encoding="utf8")) if a["code"] == "colonial"][0]["catalogue_ids"]
assert set(ids) == set(T), set(ids) ^ set(T)
mv = lambda x: x + random.choice((-1, 1)) * random.randint(1, 40)
ctrl = [{mv(k) for k in K} for _ in range(N)]
hit = lambda gs, k: sum(g in k for g in gs)
def pv(real, c): return (1 + sum(x >= real for x in c)) / (len(c) + 1)
out = {}
for i in sorted(T):
    gs = T[i]; r = hit(gs, K); c = [hit(gs, k) for k in ctrl]
    oth = {g for j in T if j != i for g in T[j]}; u = set(gs)
    ro = len(u & oth); co = [len({mv(g) for g in u} & oth) for _ in range(N)]
    out[i] = dict(groups=len(gs), different=len(u), known=r, share=round(r / len(gs), 2), control_known=round(sum(c) / N, 2), p_known=round(pv(r, c), 4),
                  shared_with_others=ro, control_shared=round(sum(co) / N, 2), p_shared=round(pv(ro, co), 4), max=max(gs))
if __name__ == "__main__":
    for i, o in out.items(): print(i, *(f"{k}={v}" for k, v in o.items()))
    R = [i for i in T if i not in OWN]; g = [x for i in R for x in T[i]]
    c = [hit(g, k) for k in ctrl]
    print(f"\n81 telegrams without own clear copy: {len(g)} groups, known {hit(g, K)} = {hit(g, K)/len(g):.1%}; control mean {sum(c)/N:.1f}, max {max(c)}")
    a = [x for i in OWN for x in T[i]]; print(f"10 with own clear copy: {len(a)} groups, known {hit(a, K)} = {hit(a, K)/len(a):.1%}")
    print("no known group:", [i for i in out if not out[i]["known"]])
    print("no group shared with another:", [i for i in out if not out[i]["shared_with_others"]])
    print("weak on both (p>0.05):", [i for i, o in out.items() if o["p_known"] > .05 and o["p_shared"] > .05])
    print("groups over 46500 and under 60000, or over 62000:", {i: [x for x in T[i] if 46500 < x < 60000 or x > 62000] for i in T if any(46500 < x < 60000 or x > 62000 for x in T[i])})
    (H / "colonial_test.json").write_text(json.dumps(out, indent=0), encoding="utf8")

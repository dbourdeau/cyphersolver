"""Test the 166PO/B/42 alphabet table and every 1775-1815 numeric key of the repository against the 1798 letter.
Usage: run_candidates.py REPO LIST CIPHER CORPUS"""
import sys, subprocess, re, json, random, csv, io
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from score_key import groups, LM, score, norm
repo, lst, cph, corp = sys.argv[1:5]
gs = groups(cph); read = [g for g in gs if g is not None]; lm = LM(corp)

B42 = """641 t,642 k,643 c,781 f,782 o,783 s,784 p,785 h,811 z,812 a,813 y,814 e,850 ,931 b,932 g,933 m,934 x,977 ,1015 ,1051 q,1052 d,1053 i,1054 n,1055 u,1171 l,1172 r,1173 v,
211 f,212 m,213 t,214 d,215 a,331 z,332 y,333 c,334 i,340 ,461 l,462 v,463 g,581 u,582 x,583 n,584 o,690 ,691 k,692 e,693 h,694 s,695 p,701 q,702 r,703 b,748 ,
531 m,532 o,533 q,534 b,535 k,536 v,537 ,621 n,622 x,623 c,624 e,749 ,761 i,762 a,763 r,764 u,765 s,834 ,881 d,882 z,883 g,884 f,991 h,992 l,993 p,994 t,995 y,
11 x,12 c,13 a,14 i,31 r,32 u,33 d,41 q,42 t,43 p,44 l,45 m,49 ,51 v,52 o,53 n,54 h,61 b,62 e,63 g,64 k,66 ,71 f,72 s,73 y,74 z,91 ,
1175 mufti,1176 alexandre mourousi,1177 autriche,1178 prince,1179 krajova,1180 ametis effendi,1181 kili,1182 aleco bei prince de valachie,1183 le general marmont,1184 montenegrins,1185 kodrica,1186 konigsberg,1187 cour"""
keys = {"166PO/B/42": {int(x.split()[0]): " ".join(x.split()[1:]) for x in B42.replace("\n", "").split(",")}}

def parse(path, txt):
    k = {}
    if path.endswith(".json"):
        try: d = json.loads(txt)
        except Exception: return k
        def walk(o):
            if isinstance(o, dict):
                for a, b in o.items():
                    if re.fullmatch(r"\d{1,4}", str(a)) and isinstance(b, str): k[int(a)] = b
                    else: walk(b)
        walk(d); return k
    for row in csv.reader(io.StringIO(txt), delimiter="," if path.endswith(".csv") else "\t"):
        for i in range(min(2, len(row) - 1)):
            if re.fullmatch(r"\d{1,4}", row[i].strip()): k.setdefault(int(row[i]), row[i+1]); break
    return k

for p in open(lst).read().split():
    t = subprocess.run(["git", "-C", repo, "show", "origin/HEAD:" + p], capture_output=True).stdout.decode("utf-8", "ignore")
    k = parse(p, t)
    if len(k) >= 40: keys[p.replace("targets/", "")] = k

res = []; seen = set()
for name, k in keys.items():
    k = {a: norm(b) for a, b in k.items()}
    sig = tuple(sorted(k.items()))
    if sig in seen: continue
    seen.add(sig)
    cov = sum(g in k for g in read) / len(read)
    real = score(k, gs, lm)
    if real == float("-inf"): res.append((name, len(k), cov, None, None, None)); continue
    rng = random.Random(1798); ks = sorted(k); c = []
    n = 2000 if cov >= .15 else 200
    for _ in range(n):
        v = [k[a] for a in ks]; rng.shuffle(v); s = score(dict(zip(ks, v)), gs, lm)
        if s != float("-inf"): c.append(s)
    m = sum(c)/len(c); sd = (sum((x-m)**2 for x in c)/len(c))**.5 or 1
    res.append((name, len(k), cov, real, (real-m)/sd, sum(x >= real for x in c)/len(c)))
res.sort(key=lambda r: -(r[4] if r[4] is not None else -99))
print("tested", len(res), "distinct tables;", len(read), "readable groups,", len(set(read)), "distinct, max", max(read))
for r in res[:14] + [r for r in res if r[0].startswith(("166PO", "delacroix", "bouille", "grasse", "sartine"))]:
    print("%-70s n=%4d cov=%.2f score=%s z=%s p=%s" % (r[0][:70], r[1], r[2], *["%.3f" % x if x is not None else "-" for x in r[3:]]))
print("PASS:", [r[0] for r in res if r[4] is not None and r[4] >= 5 and r[5] == 0 and r[2] >= .5])

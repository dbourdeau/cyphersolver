"""Test 6: the frozen key against the words written above the numbers (Wien 245, images 252, 254 to 257).
Usage: python3 -I -B test6.py key.tsv COPY.txt..."""
import collections, csv, random, re, sys, unicodedata


def norm(t):
    t = t.lower().replace("ſ", "s")
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    return re.sub("[^a-z]+", "", t.replace("j", "i").replace("y", "i").replace("v", "u").replace("w", "u"))


def series(g):
    m = re.search(r"\d+", g)
    if not g[0].isdigit():
        return "name"
    for a in (49, 99, 1399, 2099, 3099):
        if int(m[0]) <= a:
            return a
    return 5000


key = {r[0].replace(".", ""): r for r in list(csv.reader(open(sys.argv[1], encoding="utf-8"), delimiter="\t"))[1:]}


def value(g):
    m = re.fullmatch(r"([A-Za-z]?\d+)(?:([=_])(\d))?", g)
    if not m:
        return None
    n, s, c = m.groups()
    if g in key:
        r = key[g]
        cut = 0
    elif s and n + s in key:
        r = key[n + s]
        cut = 0
    elif n in key:
        r = key[n]
        cut = int(c) if s == "=" else 0
    else:
        return None
    if r[1].startswith("(null"):
        return "", r[2], r[0], r[3]
    v = re.sub(r"\(.*?\)", "", r[1]).split("/")[0].strip().rstrip("?").strip()
    return norm(v[cut:]), r[2], r[0], r[3]


TIT = {"uexc": "ue", "uex": "ue"}
pairs = []
nulls = 0
for p in sys.argv[2:]:
    t = "".join(l for l in open(p, encoding="utf-8") if not l.startswith("#"))
    t = re.sub(r"\[:\*.*?:\]", " ", t, flags=re.S)
    t = re.sub(r"\[x:[^\[\]]*\]|\[x\]", " ", t)
    t = re.sub("«[^»]*»", " ", t).replace("[ins:", " ").replace("]", " ")
    for m in re.finditer(r"(\S+?)\{([^}]*)\}|(\S+)", t):
        if m[1]:
            pairs.append((m[1].replace(".", ""), m[2]))
        elif m[3][0].isdigit():
            v = value(m[3])
            print("no word above:", m[3], "key:", v and (v[0] or "null"))
print("places", len(pairs), "distinct", len(set(pairs)))
known = [(g, w, value(g)) for g, w in pairs]
no = [(g, w) for g, w, v in known if v is None]
print("without value in the key:", len(no), " ".join(f"{g}={w}" for g, w in no))
known = [k for k in known if k[2] is not None]


def ok(v, w):
    a, b = norm(v), norm(w)
    return TIT.get(a, a) == TIT.get(b, b)


for name, f in (("all grades", lambda v: True), ("grades A and B", lambda v: v[1] in "AB"), ("grade C", lambda v: v[1] == "C"), ("grade D", lambda v: v[1] == "D"),
                ("source not image 253", lambda v: "245 image 253" not in v[3])):
    ks = [k for k in known if f(k[2])]
    hit = sum(ok(v[0], w) for g, w, v in ks)
    vals = {v[2]: v[0] for g, w, v in ks}
    by = collections.defaultdict(list)
    allv = {}
    for g in key:
        r = key[g]
        x = ("" if r[1].startswith("(null") else norm(re.sub(r"\(.*?\)", "", r[1]).split("/")[0].strip().rstrip("?")), r[2], g, r[3])
        if f(x):
            allv[g] = x[0]
            by[series(g)].append(g)
    rnd = random.Random(6)
    best = 0
    for _ in range(5000):
        q = {}
        for l in by.values():
            vs = [allv[g] for g in l]
            rnd.shuffle(vs)
            q.update(zip(l, vs))
        best = max(best, sum(ok(q[v[2]], w) for g, w, v in ks))
    d = {(g, w): ok(v[0], w) for g, w, v in ks}
    n = len(ks)
    print(f"{name}: {hit}/{n} = {hit/n:.3f}; distinct pairs {sum(d.values())}/{len(d)}; best of 5000 shuffled {best}/{n} = {best/n:.3f}", "PASS" if n >= 20 and hit / n >= .70 and hit / n >= best / n + .30 else "not passed")
for g, w, v in known:
    if not ok(v[0], w):
        print("conflict", g, "above:", w, "key:", v[0] or "null", v[1])

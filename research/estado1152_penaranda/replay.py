#!/usr/bin/env python3
"""Recount every figure of README.md from pairs.tsv and key.tsv. No network. Exit 0 if nothing differs.
Takes a few minutes (200 control tables). Run: python3 -I -B replay.py"""
import collections, csv, hashlib, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# margin text of image 8 as copied, letters only (v=u, j=y=i, c-cedilla=z, n-tilde=n), ? = letter lost
CLEAR8 = ("??aplaza???enotieneotra?ormaparaserproueidasinoesdeualencianasiesteanonosolonohaquedadoungranoentodoelcambresi"
 "peroniunuilageniunacampanaafirmameelcondedelaruelqueporestetiemposuelenhauerentradoumedidasdegranoemcambraiiquenolleganesteano"
 "auelenemigonossacodelasuspensionenqueestauamosellunesporqueretirotodalagentequeteniaencondeienlosotrospuestosiincorporandola"
 "consigotomolamismamarchaquehauiatrahidolabueltadequenoihauiendohechoalauerdadunaguerrademenoshonorparatanpoderosaarmadacomo"
 "hatenidoquederuidoiespauientoparanuestrapobregentehallandoseencondeinbiauaregimientosdecandiadicenqueensocorrodelosliegeses"
 "contraelelectordecoloniamas")
bad = []


def check(name, got, want):
    print(("ok   " if got == want else "DIFF ") + name + ": " + str(got))
    if got != want:
        bad.append(name)


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("# ")), delimiter="\t", quoting=csv.QUOTE_NONE))


def score(key, toks, trace=False):
    m, prev = len(CLEAR8), [0] * (len(CLEAR8) + 1)
    for sign, unc in toks:
        w = key.get(sign) if unc == "0" else None
        span = 4 if w else 12
        cur = [max(prev[max(0, j - span):j + 1]) for j in range(m + 1)]
        if w:
            k = CLEAR8.find(w)
            while k >= 0:
                if prev[k] + 1 > cur[k + len(w)]:
                    cur[k + len(w)] = prev[k] + 1
                k = CLEAR8.find(w, k + 1)
        prev = cur
    return max(prev)


key, pairs = read("key.tsv"), read("pairs.tsv")
K = {r["sign"]: r for r in key}
solid = {r["sign"]: r["value"] for r in key if r["status"] == "solid"}
check("solid values", len(solid), 85)
check("weak values", len(key) - len(solid), 34)
old = "signe\tvaleur\tstatut\taccords\tplaces_sans_ambiguite\tplaces_alignees\n" + "".join(
    "\t".join([r["sign"], r["value"], {"solid": "solide", "weak": "faible"}[r["status"]], r["agreeing"],
               r["pinned_places"], r["aligned_places"]]) + "\n" for r in key)
check("frozen key SHA-256", hashlib.sha256(old.encode()).hexdigest(),
      "2a53f036d0525e069f7ee938584fd29c7a0e00ee884292d57f35cb12af10c54e")

un = collections.defaultdict(collections.Counter)
for r in pairs:
    if r["image"] != "8" and r["pinned"] == "1":
        un[r["sign"]][r["clear_aligned"]] += 1
for r in key:
    c = un[r["sign"]]
    n, t = c[r["value"]], sum(c.values())
    ok = (n, t) == (int(r["agreeing"]), int(r["pinned_places"])) and \
         (r["status"] == "solid") == (n >= 2 and 3 * n >= 2 * t)
    if not ok:
        bad.append("key " + r["sign"])
print("key rule checked on", len(key), "signs")
check("signs copied, images 3-6", sum(r["image"] != "8" for r in pairs), 1523)

p8 = [r for r in pairs if r["image"] == "8"]
toks = [(r["sign"], r["uncertain"]) for r in p8]
cases = [r for r in p8 if r["uncertain"] == "0" and r["sign"] in solid]
check("signs copied, image 8", len(p8), 421)
check("uncertain, image 8", sum(r["uncertain"] == "1" for r in p8), 10)
check("not among solid values", sum(r["uncertain"] == "0" and r["sign"] not in solid for r in p8), 18)
check("not in the table at all", sum(r["uncertain"] == "0" and r["sign"] not in K for r in p8), 8)
check("cases", len(cases), 393)
check("agreeing (dynamic programme)", score(solid, toks), 302)
check("agreeing (listed in pairs.tsv)", sum(r["agree"] == "1" for r in cases), 302)
d = collections.defaultdict(list)
for r in cases:
    d[r["sign"]].append(r["agree"] == "1")
check("distinct signs", len(d), 70)
check("distinct signs, most places agree", sum(2 * sum(v) > len(v) for v in d.values()), 56)
check("distinct signs, all places agree", sum(all(v) for v in d.values()), 22)
for a, b, want in ((1, 3, (4, 56)), (4, 23, (298, 337))):
    q = [r for r in cases if a <= int(r["line"]) <= b]
    check("after the fact, lines %d-%d" % (a, b), (sum(r["agree"] == "1" for r in q), len(q)), want)

rnd, names, res = random.Random(1152), sorted(solid), []
for _ in range(200):
    v = [solid[s] for s in names]
    rnd.shuffle(v)
    res.append(score(dict(zip(names, v)), toks))
check("best of 200 controls", max(res), 104)
check("passes", 302 / 393 >= .85 and 302 / 393 >= max(res) / 393 + .30, False)

n = lambda s: s.replace("v", "u").replace("j", "i").replace("y", "i").replace("ñ", "n")
S = [r for r in key if r["status"] == "solid"]
check("solid values also in K2c, same", sum(bool(r["k2c"]) and n(r["k2c"]) == n(r["value"]) for r in S), 72)
check("solid values also in K2c, different", [r["sign"] for r in S if r["k2c"] and n(r["k2c"]) != n(r["value"])],
      ["33", "31", "29", "du", "30"])
check("solid signs not in K2c", [r["sign"] for r in S if not r["k2c"]],
      ["q", "tin", "11", "177", "19", "o", "van", "vin"])
sys.exit(1 if bad else 0)

"""Joint alignment R1039 + R2052 + R2032. usage: main.py DIR OUT mode cap   mode = key | hold<k> | unlinked | shuffle"""
import hashlib, json, random, re, sys
from multiprocessing import Pool
sys.path.insert(0, sys.argv[1])
import bsearch2, dev7
from align_c import *

SPL = {"5^_ 1^_ 9 :? 8 2 2": ["5^_ 1^_ 9", "8 2 2"], "6 2^_ 3^_ 1 2^.. 6": ["6 2^_ 3^_", "1 2^.. 6"], "1 7^. 5^. 1 4 2": ["1 7^. 5^.", "1 4 2"],
       "7^_ 3^_ 3 4^.. 5": ["7^_ 3^_", "3 4^.. 5"], "7^_ . 2^_ 1^_ 1^_": ["7^_", "2^_ 1^_ 1^_"]}
SET = [(.05, (.6, .25, .15)), (.1, (.5, .3, .2))]
h = lambda s: int(hashlib.sha256(("rechteren1785-3112" + s).encode()).hexdigest(), 16)

def r1039():
    out = []
    for l in (HERE / "R1039_groups.tsv").open(encoding="utf-8"):
        raw = l.rstrip("\n").split("\t")[0]
        for part in SPL.get(raw, [raw]):
            dg = re.sub(r"[^0-9]", "", re.sub(r"\^(\.\.|\.|_)", "", part)); mk = re.findall(r"\^(\.\.|\.|_)", part)
            m = "" if not mk else (":" if mk[0][0] == "." else "_")
            if re.search(r"(^| )\?( |$)|:\?", part) or part.startswith(("6?_", "9?_")): m = "?" + str(len(out))
            out.append((dg + m, part))
    raw = (HERE / "R1039_decipherment.txt").read_text(encoding="utf-8")
    raw = raw[raw.index("Bij mijn arrivement"):raw.index("faciliteeren.") + 13]
    return out, raw

def r2052():
    t = (HERE / "R2052_marked_groups.txt").read_text(encoding="utf-8").split("\n\n", 1)[1]
    raw = (HERE / "R2052_known_pair.txt").read_text(encoding="utf-8").split("normalization)")[1].split("## Ciphertext")[0]
    return [(a + {"": "", "\"": ":", "~": "_", "=": "_"}[b], a + b) for a, b in re.findall(r"(\d+)([~=\"]?)", t)], raw

def r2032():
    s = (HERE / "R2032_known_pair.txt").read_text(encoding="utf-8")
    t = s.split("transcription)\n")[1].split("Mark classes")[0]
    raw = s.split("normalization)")[1].split("## Ciphertext")[0]
    return [(a + {"": "", "\x27\x27": ":", "_": "_", "__": "_"}[b], a + ("^" + b if b else "")) for a, b in re.findall(r"(\d+)(?:\^(\x27\x27|__|_))?", t)], raw

DOCS = {"R1039": r1039(), "R2052": r2052(), "R2032": r2032()}
TXT = {k: words_to_text(v[1]) for k, v in DOCS.items()}

def job(a):
    tokens, order, si, rev, cap = a
    parts = dev7.lex3(); eps, mw = SET[si]; lx = dev7.mix(parts, lexicon(), mw)
    bsearch2.prior = dev7.make_prior(eps, 3, .05)
    tk, text, st, anc, off = [], "", {0}, [], {}
    for d in order:
        off[d] = (len(tk), len(text))
        tk += tokens[d]; st |= {len(text) + x for x in TXT[d][1]}; text += TXT[d][0]
        anc.append((len(tk), len(text)))
    r = bsearch2.search(tk, text, st, lx, alpha=.5, cap=cap, reverse=rev, anchors=anc[:-1])
    if not r: return None
    return r[1], {d: [(x - off[d][1], y - off[d][1]) for x, y in r[0][off[d][0]:off[d][0] + len(tokens[d])]] for d in order}

def ensemble(tokens, cap, pool):
    orders = (("R1039", "R2052", "R2032"), ("R2032", "R2052", "R1039"))
    rs = [r for r in pool.map(job, [(tokens, o, s, v, cap) for o in orders for s in (0, 1) for v in (False, True)], chunksize=1)]
    if any(r is None for r in rs): raise SystemExit("run without path")
    votes = {d: [Counter(r[1][d][i] for r in rs) for i in range(len(tokens[d]))] for d in tokens}
    seg = {d: [v.most_common(1)[0] for v in votes[d]] for d in tokens}          # plurality piece, support out of 8
    return {d: [(TXT[d][0][a:b], n, a, b) for (a, b), n in seg[d]] for d in tokens}, [round(r[0], 1) for r in rs]

if __name__ == "__main__":
    out, mode, cap = sys.argv[2], sys.argv[3], int(sys.argv[4])
    tokens = {d: [t for t, _ in v[0]] for d, v in DOCS.items()}
    for d in tokens: print(d, len(tokens[d]), "groups", len(TXT[d][0]), "letters")
    masked = {}
    if mode == "shuffle": random.Random(1).shuffle(tokens["R1039"])
    if mode == "unlinked": tokens = {d: [f"{d}|{t}" for t in v] for d, v in tokens.items()}
    if mode.startswith("hold"):
        k = int(mode[4:]); al = Counter(t for v in tokens.values() for t in v); occ = defaultdict(list)
        for i, t in enumerate(tokens["R1039"]): occ[t].append(i)
        reps = sorted((t for t in occ if al[t] > 1), key=h)
        for t in reps[k::5]:
            i = occ[t][h("occ" + t) % len(occ[t])]; masked[i] = t; tokens["R1039"][i] = f"MASK{i}"
    with Pool(8) as pool: res, sc = ensemble(tokens, cap, pool)
    json.dump({"mode": mode, "cap": cap, "scores": sc, "tokens": tokens, "raw": {d: [r for _, r in v[0]] for d, v in DOCS.items()}, "seg": res, "masked": masked}, open(out, "x"))
    print("written", mode)


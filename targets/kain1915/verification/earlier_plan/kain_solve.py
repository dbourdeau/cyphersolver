"""Frozen test of PLAN_kain1915.md: two-digit simple substitution (homophones allowed) on the Kain 1915 message.
usage: python3 -I kain_solve.py settled_transcription.txt corpora_dir out.json
Hypotheses: offset 0 and offset 1 pairing; languages German and French. 200 restarts per run; nulls: 20 digit shuffles
and 20 pair-order shuffles per hypothesis and language. Seeded, so reruns reproduce."""
import sys, re, json, math, random, collections, unicodedata
from multiprocessing import Pool

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def clean(text, lang):
    t = text
    s, e = t.find("*** START"), t.find("*** END")
    if s > 0 and e > s: t = t[s:e]
    t = t.upper()
    if lang == "de":
        for a, b in (("Ä", "AE"), ("Ö", "OE"), ("Ü", "UE"), ("ß", "SS")): t = t.replace(a, b)
    t = unicodedata.normalize("NFKD", t)
    return "".join(c for c in t if c in A)

def model(files, lang):
    txt = "".join(clean(open(f, encoding="utf-8", errors="ignore").read(), lang) for f in files)
    c = collections.Counter(txt[i:i+4] for i in range(len(txt)-3))
    tot = sum(c.values()); floor = math.log10(0.01/tot)
    u = collections.Counter(txt); ut = sum(u.values())
    G["uni_last"] = [u.get(L, 0) / ut + 1e-6 for L in A]
    return {k: math.log10(v/tot) for k, v in c.items()}, floor, len(txt)

def load_kain(path):
    t = open(path, encoding="utf-8").read().split("# page:")[2]
    return "".join(g for g in re.sub(r"\[[^\]]*\]", "", t).split()[0:] if g.isdigit() and len(g) == 5)

G = {}
def init(q, fl, uni=None, W=1.0): G["q"], G["fl"], G["uni"], G["W"] = q, fl, uni, W

def solve(args):
    """Simulated annealing on symbol->letter, score = 4-gram log-prob - W * chi-square of letter counts vs the model's unigrams."""
    syms, seed, restarts = args
    q, fl, uni, W = G["q"], G["fl"], G["uni"], G.get("W", 1.0)
    rnd = random.Random(seed)
    alph = sorted(set(syms)); idx = {s: i for i, s in enumerate(alph)}
    seq = [idx[s] for s in syms]; n = len(seq)
    cnt_sym = collections.Counter(seq)
    exp = [uni[L] * n for L in range(26)]
    def full(key):
        t = "".join(A[key[s]] for s in seq)
        ng = sum(q.get(t[j:j+4], fl) for j in range(n-3))
        lc = collections.Counter(key[s] for s in seq)
        chi = sum((lc.get(L, 0) - exp[L]) ** 2 / exp[L] for L in range(26))
        return ng - W * chi, ng
    best = (-1e18, None, None)
    for r in range(restarts):
        key = [rnd.randrange(26) for _ in alph]
        sc, ng = full(key); T = T0
        cur = (sc, key[:])
        for it in range(ITERS):
            s = rnd.randrange(len(alph)); old = key[s]; key[s] = rnd.randrange(26)
            ns, nng = full(key)
            if ns >= sc or rnd.random() < math.exp((ns - sc) / T): sc = ns
            else: key[s] = old
            T = max(0.05, T * DECAY)
            if sc > cur[0]: cur = (sc, key[:])
        if cur[0] > best[0]: best = (cur[0], cur[1], full(cur[1])[1])
    sc, key, ng = best
    return sc, "".join(A[key[s]] for s in seq), {alph[i]: A[k] for i, k in enumerate(key)}

WEIGHT = 0.3
ITERS = 30000
T0 = 4.0
DECAY = 0.99985

def main():
    trans, cdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
    digits = load_kain(trans); assert len(digits) == 340, len(digits)
    langs = {"de": [f"{cdir}/pg22367.txt", f"{cdir}/pg2229.txt", f"{cdir}/pg6498.txt"], "fr": [f"{cdir}/pg17489.txt"]}
    res = {"digits": digits}
    for lang, files in langs.items():
        q, fl, ntxt = model(files, lang)
        res[f"model_{lang}_letters"] = ntxt
        with Pool(16, initializer=init, initargs=(q, fl, G["uni_last"], WEIGHT)) as pool:
            for off in (0, 1):
                d = digits[off:]; pairs = [d[i:i+2] for i in range(0, len(d)-1, 2)]
                rnd = random.Random(1000 + off)
                jobs = [(pairs, 1, 200)]
                for k in range(20):
                    ds = list(digits); rnd.shuffle(ds); ds = "".join(ds)[off:]
                    jobs.append(([ds[i:i+2] for i in range(0, len(ds)-1, 2)], 100+k, 200))
                for k in range(20):
                    ps = pairs[:]; rnd.shuffle(ps); jobs.append((ps, 200+k, 200))
                r = pool.map(solve, jobs)
                real = r[0]; dsh = [x[0] for x in r[1:21]]; psh = [x[0] for x in r[21:41]]
                mu = sum(psh)/20; sd = (sum((x-mu)**2 for x in psh)/19) ** 0.5
                res[f"{lang}_off{off}"] = {"score": real[0], "decrypt": real[1], "key": real[2],
                    "digit_shuffle_scores": dsh, "pair_shuffle_scores": psh, "pair_shuffle_best": max(psh),
                    "z_vs_pair_shuffles": (real[0]-mu)/sd if sd else None, "beats_best_by_3sd": real[0] > max(psh) + 3*sd,
                    "best_pair_shuffle_decrypt": r[21 + psh.index(max(psh))][1]}
                print(lang, off, round(real[0], 1), "pair-shuffle best", round(max(psh), 1), "sd", round(sd, 2),
                      "z", round((real[0]-mu)/sd, 2) if sd else None, "\n ", real[1], flush=True)
    json.dump(res, open(out, "w"), indent=1)

if __name__ == "__main__":
    main()

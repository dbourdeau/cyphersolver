"""Key search on both letters together, on the transcriptions made before the key was known.
The two runs behind "2 of 40 starts":
  python run_search.py 60000 4 1 --controls    1 of 4 starts found the core key (score -1.982); 8 synthetic controls
  python run_search.py 80000 36 100            1 of 36 starts found it (score -1.933)
Arguments: steps per start, number of starts, first random seed.
For the later rerun that did not find it: python run_search.py 120000 40 100 --final   (transcriptions as published)"""
import random, re, sys, time
from multiprocessing import Pool, cpu_count
import numpy as np
from italian_model import AL, IX, K, HERE
from scheme_search import anneal, corpus, observed, sc, show
def first_draft(name):
    """runs of unmarked figures; letters, marked figures, wavy signs and clear text break a run"""
    out, cur = [], ""
    for line in (HERE / name).read_text().splitlines():
        if line.startswith("#"): continue
        for t in re.sub(r"\[.*?\]", " C ", line).split():
            if t[0].isdigit() and len(t) == 1: cur += t
            elif cur: out.append(cur); cur = ""
    return out + ([cur] if cur else [])
def final(name):
    out, cur = [], ""
    text = "\n".join(l for l in (HERE / name).read_text().splitlines() if not l.startswith("#"))
    for t in re.findall(r"\{[^}]*\}|\S+", text):
        if t in set("01234589"): cur += t
        elif t in ("6", "7", "+"): pass
        elif cur: out.append(cur); cur = ""
    return out + ([cur] if cur else [])
if "--final" in sys.argv: RUNS = final("november_cipher.txt") + final("january_cipher.txt")
else: RUNS = first_draft("november_first_draft.txt") + first_draft("january_first_draft.txt")
NDIG = sum(map(len, RUNS)); C = None
def init():
    global C; C = corpus()
def synthetic(seed, design):
    """Guicciardini text not used in the model, written in a random code and cut into runs like the real ones"""
    p1 = np.load(HERE / "italian_letters.npy"); rng = random.Random(seed)
    txt = (HERE / "holdout.txt").read_text(); st = rng.randrange(len(txt) - 1200)
    order = sorted(AL, key=lambda c: -p1[IX[c]]); code = {}
    if design == "prefix":
        ds = list("0123456789"); rng.shuffle(ds); pre, sing = ds[:3], ds[3:8]
        for i, c in enumerate(order[:5]): code[c] = sing[i]
        pairs = [a + b for a in pre for b in ds]; rng.shuffle(pairs)
        for i, c in enumerate(order[5:]): code[c] = pairs[i]
    else:
        pool = list("01234589") + [a + b for a in "01234589" for b in "0123458967"]; rng.shuffle(pool)
        for i, c in enumerate(order): code[c] = pool[i]
    ct, i = "", st
    while len(ct) < NDIG: ct += code[txt[i]]; i += 1
    runs, k = [], 0
    for r in RUNS: runs.append(ct[k:k+len(r)]); k += len(r)
    return runs, code
def job(a):
    kind, seed, iters, first = a
    runs, code = (RUNS, None) if kind == "letters" else synthetic(seed, kind)
    obs, n = observed(runs)
    best, ln, d1, d2 = anneal(C, obs, iters, seed + first, 30.0, 0.5, 0.3)
    info = ""
    if code:
        tl = np.array([len(code[c]) for c in AL]); t1 = np.array([int(code[c][0]) for c in AL]); t2 = np.array([int(code[c][-1]) for c in AL])
        true = sc(C, tl, t1, t2, np.empty(2 * len(C) + 8, dtype=np.int64), obs) / n
        ok = sum(ln[i] == tl[i] and d1[i] == t1[i] and (tl[i] == 1 or d2[i] == t2[i]) for i in range(K))
        info = f"true key {true:.3f}, letters right {ok}/20"
    return kind, seed, best / n, info, show(ln, d1, d2)
if __name__ == "__main__":
    t = time.time(); iters, starts, first = (int(x) for x in sys.argv[1:4])
    jobs = [(d, s, iters, first) for d in ("prefix", "any") for s in range(4)] if "--controls" in sys.argv else []
    jobs += [("letters", s, iters, first) for s in range(starts)]
    with Pool(min(12, cpu_count()), initializer=init) as p: res = p.map(job, jobs, chunksize=1)
    for kind, seed, s, info, key in res:
        if kind != "letters": print(f"control {kind} {seed}: {s:.3f}  {info}")
    real = sorted((r for r in res if r[0] == "letters"), key=lambda r: -r[2])
    print("scores:", " ".join(f"{r[2]:.3f}" for r in real))
    for r in real[:8]: print(f"   {r[2]:.3f}  {r[4]}")
    print("sec", round(time.time() - t))

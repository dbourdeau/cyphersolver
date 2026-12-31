import sys, csv, random, time
sys.path.insert(0, sys.argv[1])
from align_c import *
from lex2 import lex_all

def windows():
    out = []
    rows = [r for r in csv.reader((HERE / "R1036_tokens.tsv").open(encoding="utf-8"), delimiter="\t")][1:]
    good = [(r[1], norm(r[3])) for r in rows if len(r) > 3 and not any(c in r[3] for c in "<>?[]*") and 0 < len(norm(r[3])) <= LMAX]
    for a in (0, 430, 860, 1080):
        w = good[a:a + 429]
        rnd = random.Random(a)
        # thin the repeats until the number of distinct groups is that of R1039 (about 320)
        tk = [t for t, _ in w]
        k = 0
        while len(set(tk)) < 320:
            c = Counter(tk); i = rnd.choice([j for j, t in enumerate(tk) if c[t] > 1]); tk[i] = f"u{k}"; k += 1
        out.append((tk, [v for _, v in w]))
    return out

if __name__ == "__main__":
    lex = lex_all(False)
    W = windows()
    for tk, v in W:
        c = Counter(tk); print(len(tk), len(c), sum(n > 1 for n in c.values()), len("".join(v)))
    # the clear text of R1036 is a chain of values: word starts unknown, so wb is neutral here
    for eps, alpha in [(.05, .5), (.2, .5), (.05, .05), (.05, 3), (.2, .05), (.2, 3)]:
        res = []
        for tk, v in W:
            tx = "".join(v)
            seg, conf, path, sc = run(tk, tx, set(), lex, eps=eps, wb=1.0, alpha=alpha)
            true = []; p = 0
            for x in v: true.append((p, p + len(x))); p += len(x)
            c = Counter(tk)
            ok = [a == b for a, b in zip(path, true)]
            hi = [o for o, q in zip(ok, conf) if q > .9]
            rp = [o for o, t in zip(ok, tk) if c[t] > 1]
            res.append(f"{sum(ok)/len(ok):.2f} (conf>.9 {sum(hi)}/{len(hi)}; rep {sum(rp)}/{len(rp)})")
        print(eps, alpha, res, flush=True)


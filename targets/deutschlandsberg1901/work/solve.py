"""Solve from the frozen text. Key from lines R1-R3 only (DESIGN: R4 is held out).
usage: solve.py [variant ...]   (default: folded bare single)"""
import sys, os, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solver
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(reverse=False):
    rows = list(csv.DictReader(open(os.path.join(HERE, "transcription.tsv"), encoding="utf-8"), delimiter="\t"))
    lines = collections.OrderedDict()
    for r in rows:
        L = lines.setdefault(int(r["line"]), [])
        if r["gap_before"] == "/" or not L: L.append([])
        L[-1].append(r["sign"])
    if reverse:
        lines = collections.OrderedDict((k, [w[::-1] for w in v[::-1]]) for k, v in lines.items())
    return lines

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--reverse"]
    lines = load("--reverse" in sys.argv)
    train = [w for k in (1, 2, 3) for w in lines[k]]
    # a sign no reader could classify (X) is left out of the search and decodes as "?"
    tw = [[s for s in w if s != "X"] for w in train]
    for variant in (args or ["folded", "bare", "single"]):
        res = solver.solve(tw, variant, seeds=range(24))
        seed, m, sc = res[0]
        print(f"== {variant}: best score {sc:.1f} (seed {seed}); next {[round(r[2], 1) for r in res[1:6]]}")
        for k in (1, 2, 3, 4):
            print(f"  R{k}: " + " ".join(solver.decode(lines[k], m)))
        print("  key:", " ".join(f"{s}={v}" for s, v in sorted(m.items())))
        unseen = sorted({s for w in lines[4] for s in w} - set(m))
        print("  signs of R4 not in R1-R3:", unseen)

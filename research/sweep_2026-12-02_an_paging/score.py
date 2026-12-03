"""score.py <setdir> : run det.py (glyph count) and det2.py (sign runs) over setdir/img/<unit>/pNNN.jpg -> setdir/scores.tsv (incremental)
columns: unit, page, k, rowmax, rows20, run, best"""
import sys, os
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import det, det2
def one(p):
    try:
        k, rm, r20 = det.feat(p); run, best = det2.feat(p)
        return p, k, rm, r20, run, best
    except Exception:
        return p, -1, -1, -1, -1, -1
if __name__ == "__main__":
    d = sys.argv[1]; out = os.path.join(d, "scores.tsv")
    done = set()
    if os.path.exists(out):
        for l in open(out): done.add(l.split("\t")[0] + "/" + l.split("\t")[1])
    files = []
    root = os.path.join(d, "img")
    for u in sorted(os.listdir(root)):
        for f in sorted(os.listdir(os.path.join(root, u))):
            if f.endswith(".jpg") and (u + "/" + f) not in done and os.path.getsize(os.path.join(root, u, f)) > 5000: files.append(os.path.join(root, u, f))
    print(len(files), "to score", flush=True)
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 6) as pool, open(out, "a") as fo:
        for i, (p, k, rm, r20, run, best) in enumerate(pool.imap_unordered(one, files, chunksize=8)):
            u, f = p.replace("\\", "/").split("/")[-2:]
            fo.write("%s\t%s\t%d\t%d\t%d\t%d\t%d\n" % (u, f, k, rm, r20, run, best))
            if i % 500 == 0: fo.flush(); print(i, flush=True)

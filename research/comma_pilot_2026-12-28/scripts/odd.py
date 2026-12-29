"""Pass 1b: odd lines in clean books. A cipher line the machine could not read comes out as nonsense among good neighbours.
usage: python -X utf8 odd.py parts.jsonl vocab_dir out_dir [processes]
odd_lines.tsv: single lines or short groups (1-4 lines); odd_runs.tsv: 5 or more odd lines together.
z = distance of the line's letter-model score from the book's median, in units of the book's own spread."""
import sys, os, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
Z1, Z2 = 5.0, 3.0


def work(a):
    path, vd, lo, hi = a
    df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); lp = np.load(os.path.join(vd, 'lp.npy')); A = []; B = []; nd = 0
    with open(path, 'rb') as f:
        if lo:
            f.seek(lo - 1); f.readline()
        while f.tell() < hi:
            off = f.tell(); j = json.loads(f.readline())
            for part in ('text', 'margins'):
                T = (j.get(part) or '').split('\n')
                if len(T) < 200:
                    continue
                x = core.enc('\n'.join(T) + '\n'); o = np.zeros((len(T) + 5, 7)); m = core.oddness(x, df, lp, o); o = o[:m]
                ok = o[:, 2] >= 12
                if ok.sum() < 150:
                    continue
                nd += 1; s = o[:, 5] / np.maximum(o[:, 6], 1); med = np.median(s[ok]); mad = max(1.48 * np.median(abs(s[ok] - med)), .1)
                z = np.where(ok, (med - s) / mad, np.nan)
                # median of the 12 usable neighbours on each side
                idx = np.flatnonzero(ok); zi = z[idx]; bad = zi > Z2; n = len(idx); i = 0
                while i < n:
                    if not bad[i]:
                        i += 1
                        continue
                    k = i
                    while k + 1 < n and (bad[k + 1] or (k + 2 < n and bad[k + 2])):
                        k += 1
                    near = np.concatenate([zi[max(0, i - 12):i], zi[k + 1:k + 13]]); nb = float(np.median(near)) if len(near) else 9.
                    top = float(zi[i:k + 1].max()); a0, a1 = idx[i], idx[k]
                    unk = float(o[a0:a1 + 1, 4].sum() / max(o[a0:a1 + 1, 3].sum(), 1))
                    row = (off, part, int(a0), k - i + 1, round(top, 1), round(float(zi[i:k + 1].mean()), 1), round(nb, 1), round(med, 2), round(mad, 2),
                           round(unk, 2), int(o[a0:a1 + 1, 2].sum()), ' / '.join(T[a0:min(a1 + 1, a0 + 6)]))
                    if k - i + 1 >= 5:
                        B.append(row)
                    elif top >= Z1:
                        A.append(row)
                    i = k + 1
    return A, B, nd


if __name__ == '__main__':
    path, vd, od = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 8; os.makedirs(od, exist_ok=True); t0 = time.time()
    size = os.path.getsize(path); N = n * 6; cut = [size * i // N for i in range(N + 1)]
    if not open(path, 'rb').read(1): sys.exit('empty')
    with Pool(n) as p:
        R = p.map(work, [(path, vd, cut[i], cut[i + 1]) for i in range(N)], chunksize=1)
    for k, fn in ((0, 'odd_lines.tsv'), (1, 'odd_runs.tsv')):
        rows = sorted((r for q in R for r in q[k]), key=lambda r: -(r[4] - 2 * max(r[6], 0)))
        with open(os.path.join(od, fn), 'w', encoding='utf8') as f:
            f.writelines('\t'.join(str(v).replace('\t', ' ') for v in r) + '\n' for r in rows)
        print(fn, len(rows))
    print(sum(q[2] for q in R), 'books/margins', round(time.time() - t0), 's')

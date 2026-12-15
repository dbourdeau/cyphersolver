"""winscore.py <set> [procs] : md5-dedupe images, then score each unique page for a CONCENTRATED block of sign runs.
Per 22 px band: glyphs inside runs of >=7 small, similar, closely spaced components (det2 logic). win = max over 5 consecutive bands of the sum;
tail = same but only the lower 45% of the page (trailing cipher block); frac = win / total run glyphs.
Writes <set>/win.tsv: unit page md5 win tail total frac dupcount. Incremental."""
import sys, os, hashlib
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def bands(p, R=7):
    im = Image.open(p).convert("L"); H = im.size[1]
    a = np.asarray(im, dtype=np.float32); bg = np.asarray(im.filter(ImageFilter.BoxBlur(25)), dtype=np.float32)
    d = bg - a; ink = d > max(18, np.percentile(d, 97) * 0.45)
    lab, n = ndi.label(ink, structure=np.ones((3, 3)))
    nb = H // 22 + 2; out = np.zeros(nb)
    if n == 0: return out, H
    sl = ndi.find_objects(lab); cnt = np.bincount(lab.ravel(), minlength=n + 1)[1:]
    y0 = np.array([s[0].start for s in sl]); y1 = np.array([s[0].stop for s in sl]); x0 = np.array([s[1].start for s in sl]); x1 = np.array([s[1].stop for s in sl])
    h = y1 - y0; w = x1 - x0; yc = (y0 + y1) / 2; ok = cnt >= 12
    small = ok & (h >= 6) & (h <= 24) & (w >= 3) & (w <= 22)
    idx = np.where(ok)[0]; band = (yc[idx] // 22).astype(int)
    for b in np.unique(band):
        ii = idx[band == b]; ii = ii[np.argsort(x0[ii])]; run = 0; prev = None; runh = []
        for i in ii:
            if small[i] and (prev is None or (x0[i] - prev <= 10 and abs(h[i] - (np.median(runh) if runh else 0)) <= 8)):
                run += 1; runh.append(h[i]); prev = x1[i]
            else:
                if run >= R: out[b] += run
                if small[i]: run = 1; runh = [h[i]]; prev = x1[i]
                else: run = 0; runh = []; prev = None
        if run >= R: out[b] += run
    return out, H
def one(job):
    u, f, p = job
    try:
        md5 = hashlib.md5(open(p, "rb").read()).hexdigest()
        b, H = bands(p); tot = b.sum()
        win = max((b[i:i + 5].sum() for i in range(len(b))), default=0)
        lo = int(len(b) * 0.55); tb = b[lo:]; tail = max((tb[i:i + 5].sum() for i in range(len(tb))), default=0)
        return u, f, md5, int(win), int(tail), int(tot), (win / tot if tot else 0.0)
    except Exception:
        return u, f, "ERR", -1, -1, -1, 0.0
if __name__ == "__main__":
    d = sys.argv[1]; out = os.path.join(d, "win.tsv"); done = set()
    if os.path.exists(out):
        for l in open(out): done.add(l.split("\t")[0] + "/" + l.split("\t")[1])
    jobs = []; seen_md5 = {}
    root = os.path.join(d, "img")
    for u in sorted(os.listdir(root)):
        for f in sorted(os.listdir(os.path.join(root, u))):
            p = os.path.join(root, u, f)
            if (u + "/" + f) in done or os.path.getsize(p) < 5000: continue
            jobs.append((u, f, p))
    print(len(jobs), "to score", flush=True)
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 6) as pool, open(out, "a") as fo:
        for i, r in enumerate(pool.imap_unordered(one, jobs, chunksize=8)):
            fo.write("%s\t%s\t%s\t%d\t%d\t%d\t%.3f\n" % r)
            if i % 500 == 0: fo.flush(); print(i, flush=True)

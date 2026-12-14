# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# blockmatch.py v1.0 5Dec2026: finds every scan of ZbPop 317 that shows the same physical cipher sheet as a template box.
# Image ink pattern only, at 1/4 scale, normalised cross-correlation (numpy FFT); no group is read.
# Run: python -I -B -X utf8 blockmatch.py IMG_DIR SCAN x0 y0 x1 y1 [OUT_TSV]
import sys, glob, os, re
import numpy as np
from PIL import Image, ImageFilter
S = 4
def prep(im):
    g = im.convert("L"); g = g.resize((g.size[0] // S, g.size[1] // S))
    a = np.asarray(g, dtype=np.float32); b = np.asarray(g.filter(ImageFilter.BoxBlur(6)), dtype=np.float32)
    return b - a   # ink positive
def ncc(img, t):
    th, tw = t.shape; t = t - t.mean(); t /= (np.sqrt((t ** 2).sum()) + 1e-6)
    H, W = img.shape; fh, fw = H + th, W + tw
    F = np.fft.rfft2(img, (fh, fw)); T = np.fft.rfft2(t[::-1, ::-1], (fh, fw))
    num = np.fft.irfft2(F * T, (fh, fw))[th - 1:H, tw - 1:W]
    c1 = np.cumsum(np.cumsum(np.pad(img, ((1, 0), (1, 0))), 0), 1); c2 = np.cumsum(np.cumsum(np.pad(img ** 2, ((1, 0), (1, 0))), 0), 1)
    def box(c): return c[th:, tw:] - c[:-th, tw:] - c[th:, :-tw] + c[:-th, :-tw]
    s1, s2 = box(c1), box(c2); n = th * tw
    var = np.maximum(s2 - s1 ** 2 / n, 1e-6)
    r = num / np.sqrt(var); i = np.unravel_index(np.argmax(r), r.shape)
    return float(r[i]), (int(i[1]) * S, int(i[0]) * S)
if __name__ == "__main__":
    d, sc = sys.argv[1], sys.argv[2]; x0, y0, x1, y1 = map(int, sys.argv[3:7])
    t = prep(Image.open(f"{d}/s{sc}.jpg").crop((x0, y0, x1, y1)))
    out = []
    for f in sorted(glob.glob(f"{d}/s*.jpg"), key=lambda p: int(re.search(r"s(\d+)", os.path.basename(p)).group(1))):
        n = re.search(r"s(\d+)", os.path.basename(f)).group(1)
        r, (x, y) = ncc(prep(Image.open(f)), t); out.append((r, n, x, y))
    out.sort(reverse=True)
    for r, n, x, y in out[:25]: print(f"{r:.3f}\ts{n}\t{x},{y}")
    if len(sys.argv) > 7:
        with open(sys.argv[7], "w", encoding="utf-8", newline="\n") as f:
            f.write("# AI work (Claude Opus 5.5), not checked by a person.\nncc\tscan\tx\ty\n")
            for r, n, x, y in out: f.write(f"{r:.4f}\ts{n}\t{x}\t{y}\n")

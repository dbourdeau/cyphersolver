# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# test_chunker.py v1.0 5Dec2026: crops for the single blind test (PREREG_H1 s4), same line-finding as chunker.py v1.0.
# Each held-out block is cut from its template top (HELDOUT_H1.tsv) down to the page foot, in crops of about 5 lines.
# The runner never opens these images; only blind readers A and B do.
# Run (only after KEY_FR_v1 is frozen, stamped and posted): python -I -B -X utf8 test_chunker.py IMG_DIR OUT_DIR
import sys, os, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
BLOCKS = {'s98R': (98, 'R', 215), 's70R': (70, 'R', 340), 's76L': (76, 'L', 1030), 's289L': (289, 'L', 1035)}
for name, (n, side, ytop) in BLOCKS.items():
    od = os.path.join(out, name); os.makedirs(od, exist_ok=True)
    im = Image.open(f"{src}/s{n}.jpg"); W, H = im.size
    x0, x1 = (300, W // 2 + 30) if side == "L" else (W // 2 - 30, W - 250)
    y0 = max(0, ytop - 40)
    g = im.convert("L").crop((x0, y0, x1, H)); a = np.asarray(g, np.float32); b = np.asarray(g.filter(ImageFilter.BoxBlur(15)), np.float32)
    ink = np.clip(b - a - 12, 0, None).sum(1); k = np.convolve(ink, np.ones(15) / 15, "same")
    thr = 0.18 * np.percentile(k, 99); pk = []
    for y in range(20, len(k) - 20):
        if k[y] > thr and k[y] == k[max(0, y - 18):y + 19].max():
            if not pk or y - pk[-1] > 30: pk.append(y)
    cuts = [max(0, pk[0] - 35)] + [(p + q) // 2 for p, q in zip(pk, pk[1:])] + [min(len(k), pk[-1] + 35)] if pk else []
    nl = len(cuts) - 1; c = 0
    for j in range(0, nl, 5):
        ya, yb = cuts[j], cuts[min(j + 5, nl)]
        if yb - ya < 40: continue
        c += 1; im.crop((x0, y0 + ya, x1, y0 + yb)).save(f"{od}/{name}_c{c:02d}.png")
    print(name, "lines", nl, "crops", c)

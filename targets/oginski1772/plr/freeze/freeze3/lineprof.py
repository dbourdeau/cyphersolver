# AI work (Claude Opus 5.5), not checked by a person. lineprof.py: ink-row profile of a region to find line baselines (no reading).
# Run: python -I -B -X utf8 lineprof.py IMG x0 y0 x1 y1
import sys, numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]); x0, y0, x1, y1 = map(int, sys.argv[2:6])
g = im.convert("L").crop((x0, y0, x1, y1)); a = np.asarray(g, np.float32); b = np.asarray(g.filter(ImageFilter.BoxBlur(15)), np.float32)
ink = np.clip(b - a - 12, 0, None).sum(1); k = np.convolve(ink, np.ones(9) / 9, "same")
pk = [i for i in range(5, len(k) - 5) if k[i] == k[i - 5:i + 6].max() and k[i] > 0.35 * k.max()]
print("line centres (y):", [y0 + p for p in pk])

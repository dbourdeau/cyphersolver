"""Cut known line centres into three overlapping thirds, upscaled 3x, for the transcribing agent.
Usage: strips.py image tag x0 x1 y1,y2,...   (writes img/strips/<tag>_Lnn_{1,2,3}.png)"""
import sys
from PIL import Image
fn, tag, x0, x1, ys = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
im = Image.open(fn).convert('L')
w = (x1 - x0) // 3
for n, c in enumerate([int(v) for v in ys.split(',')], 1):
    top, bot = c - 34, c + 28
    for t in range(3):
        a0 = max(x0, x0 + t * w - 50)
        a1 = min(x1, x0 + (t + 1) * w + 50)
        im.crop((a0, top, a1, bot)).resize(((a1 - a0) * 3, (bot - top) * 3), Image.LANCZOS).save(
            f'img/strips/{tag}_L{n:02d}_{t + 1}.png')
print(tag, n, 'lines')

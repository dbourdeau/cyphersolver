"""Cleaned crop of a photo with a ruler of source-pixel x coordinates along the top and y along the left.
usage: python ruled.py NUM x0 y0 x1 y1 out.jpg [width]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import strip as S

def ruled(num, x0, y0, x1, y1, out, width=1900, thr=None):
    im = S.load(num).crop((x0, y0, x1, y1))
    g = np.asarray(im.convert('L')).astype(np.float32)
    bg = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
    d = bg - g
    t = thr or 55
    v = np.clip((d - t * 0.55) / (t * 0.6), 0, 1)
    o = Image.fromarray((255 * (1 - v)).astype(np.uint8))
    sc = width / o.width
    o = o.resize((width, int(o.height * sc)), Image.LANCZOS)
    pad = 26
    canvas = Image.new('L', (o.width + pad, o.height + pad), 255)
    canvas.paste(o, (pad, pad))
    dr = ImageDraw.Draw(canvas)
    try:
        f = ImageFont.truetype('arial.ttf', 15)
    except Exception:
        f = ImageFont.load_default()
    step = 100
    for X in range((x0 // step + 1) * step, x1, step):
        px = pad + (X - x0) * sc
        dr.line((px, pad - 8, px, pad), fill=0)
        dr.text((px - 14, 2), str(X), fill=0, font=f)
    for Y in range((y0 // step + 1) * step, y1, step):
        py = pad + (Y - y0) * sc
        dr.line((pad - 6, py, pad, py), fill=0)
        dr.text((0, py - 16), str(Y)[-3:] if Y < 1000 else str(Y)[-3:], fill=0, font=f)
    canvas.save(out, quality=82)
    print(out, canvas.size)

if __name__ == '__main__':
    a = sys.argv[1:]
    ruled(int(a[0]), *map(int, a[1:5]), a[5], int(a[6]) if len(a) > 6 else 1900)

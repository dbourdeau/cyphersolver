"""Contact sheet of the signs in signs.tsv (cleaned crops with their readings)."""
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import strip as S

def clean(num, box, pad=25):
    x0, y0, x1, y1 = box
    X0, Y0 = max(0, x0 - 120), max(0, y0 - 120)
    im = S.load(num).crop((X0, Y0, x1 + 120, y1 + 120))
    g = np.asarray(im.convert('L')).astype(np.float32)
    bg = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
    v = np.clip(((bg - g) - 55 * 0.55) / (55 * 0.6), 0, 1)
    o = Image.fromarray((255 * (1 - v)).astype(np.uint8))
    return o.crop((x0 - X0 - pad, y0 - Y0 - pad, x1 - X0 + pad, y1 - Y0 + pad))

def main(tsv, out, only=None, cell=(300, 230), cols=6):
    rows = []
    for line in open(tsv, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        if only and p[6] not in only:
            continue
        rows.append(p)
    try:
        f = ImageFont.truetype('arial.ttf', 20)
    except Exception:
        f = ImageFont.load_default()
    n = len(rows)
    R = (n + cols - 1) // cols
    sheet = Image.new('L', (cols * cell[0], R * cell[1]), 255)
    dr = ImageDraw.Draw(sheet)
    for i, p in enumerate(rows):
        im = clean(int(p[0]), tuple(map(int, p[1:5])))
        im.thumbnail((cell[0] - 10, cell[1] - 40))
        cx, cy = (i % cols) * cell[0], (i // cols) * cell[1]
        sheet.paste(im, (cx + 5, cy + 5))
        dr.text((cx + 6, cy + cell[1] - 30), f"{p[5]} {'' if p[6]=='sure' else '?'} [{p[0]}]", fill=0, font=f)
        dr.rectangle((cx, cy, cx + cell[0] - 1, cy + cell[1] - 1), outline=180)
    sheet.save(out, quality=85)
    print(out, sheet.size, n)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

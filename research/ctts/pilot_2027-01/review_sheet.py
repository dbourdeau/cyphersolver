"""Sheets for deciding corrections to bands 01-02 of a pilot project.  python review_sheet.py PROJECT_DIR OUT_DIR [ctts_first]

lines.png pages: each manuscript line enlarged, box number and type name over each box.
types.png: every box of those bands, grouped by type, with band:number, so that misfits show.
Box numbers are the row numbers (from 1) in positions/<band>_positions.txt.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P, O = Path(sys.argv[1]), Path(sys.argv[2]); CT = sys.argv[3] if len(sys.argv) > 3 else "ctts"; O.mkdir(parents=True, exist_ok=True)
F = lambda s: ImageFont.truetype('arialbd.ttf', s)
names = [l.rstrip("\n").split(";")[1] for l in open(P / CT / "colors.txt", encoding="utf-8") if l.strip()]
G = {}
for img in sorted((P / 'images').glob('*_b0[12].png')):
    im = Image.open(img).convert('RGB'); rows = []
    for n, l in enumerate(open(P / CT / "positions" / (img.stem + '_positions.txt'), encoding='utf-8'), 1):
        if not l.strip(): continue
        x, y, w, h, t = l.split(); rows.append((n, float(x), float(y), float(w), float(h), names[int(t)]))
    b = img.stem[-1]; W = im.width // 2 + 40
    for half in (0, 1):
        x0 = half * (im.width // 2) - (40 if half else 0); S = 1900 / W
        c = im.crop((x0, 0, x0 + W, im.height)).resize((1900, int(im.height * S))); d = ImageDraw.Draw(c)
        for n, x, y, w, h, t in rows:
            if x + w < x0 or x > x0 + W: continue
            X, Y, X1, Y1 = (x - x0) * S, y * S, (x + w - x0) * S, (y + h) * S; col = ((210, 0, 0), (0, 110, 0), (0, 0, 210))[n % 3]
            d.rectangle((X, Y, X1, Y1), outline=col, width=1); d.text((X, max(0, Y - 30)), str(n), fill=col, font=F(14)); d.text((X, max(12, Y - 16)), t, fill=col, font=F(13))
        c.save(O / f'b{b}_{half + 1}.png')
    for n, x, y, w, h, t in rows:
        G.setdefault(t, []).append((f'{b}:{n}', im.crop((int(x) - 3, int(y) - 3, int(x + w) + 3, int(y + h) + 3))))
sheet = Image.new('RGB', (1900, 6000), 'white'); d = ImageDraw.Draw(sheet); y = 4; x = 4
for t in sorted(G):
    wd = 150 + sum(min(110, int(c.width * 70 / c.height)) + 12 for _, c in G[t][:20])
    if x > 4 and x + wd > 1890: x = 4; y += 96
    d.text((x, y + 20), t, fill=(200, 0, 0), font=F(15)); x += max(60, int(d.textlength(t, F(15))) + 8)
    for k, c in G[t]:
        s = min(70 / c.height, 110 / c.width); c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
        if x + c.width > 1890: x = 120; y += 96
        sheet.paste(c, (x, y)); d.text((x, y + 72), k, fill=(0, 0, 0), font=F(12)); x += max(c.width, 30) + 10
    x += 24
sheet.crop((0, 0, 1900, y + 100)).save(O / 'types.png')

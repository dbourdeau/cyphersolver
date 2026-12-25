"""make_bands.py PAGE... : band crops of each page (5 bands, 12% overlap, native resolution x1.2, no marks) into settle/crops/."""
import sys
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent.parent
S = H.parent.parent / 'sources/raw/manteuffel1716_r2/695-05'
OUT = H / 'settle' / 'crops'; OUT.mkdir(parents=True, exist_ok=True)
for p in sys.argv[1:]:
    im = Image.open(S / (p[:4] + '.jpg')); W, Hh = im.size
    xa, xb = (0, W // 2 + W // 40) if p[4] == 'L' else (W // 2 - W // 40, W)
    g = im.convert('L').crop((xa, 0, xb, Hh)).resize(((xb - xa) // 8, Hh // 8))
    px = g.load(); gw, gh = g.size
    rowb = [sum(px[x, y] for x in range(gw)) / gw for y in range(gh)]
    colb = [sum(px[x, y] for y in range(gh)) / gh for x in range(gw)]
    def span(v, thr):   # longest run of bright rows/columns = the page
        best, cur = (0, 0), None
        for i, b_ in enumerate(v + [0]):
            if b_ > thr and cur is None: cur = i
            if b_ <= thr and cur is not None:
                if i - cur > best[1] - best[0]: best = (cur, i)
                cur = None
        return best
    ya, yb = span(rowb, 120); ca, cb = span(colb, 120)
    X0, X1 = xa + ca * 8 - 20, xa + cb * 8 + 20; Y0, Y1 = max(0, ya * 8 - 20), min(Hh, yb * 8 + 20)
    h = (Y1 - Y0) / 5; ov = h * 0.12
    for n in range(5):
        a = max(Y0, Y0 + n*h - ov); z = min(Y1, Y0 + (n+1)*h + ov)
        c = im.crop((int(X0), int(a), int(X1), int(z))); c = c.resize((int(c.width*1.2), int(c.height*1.2)), Image.LANCZOS)
        c.save(OUT / f'{p}_b{n+1}.jpg', quality=92)
    print(p, 'bands written')

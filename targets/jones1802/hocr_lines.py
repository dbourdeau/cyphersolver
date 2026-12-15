"""Dump the OCR lines of printed Entick pages (1795_0 setting, image = page + 35) from the IA hOCR, by column.
Usage: python hocr_lines.py img/hocr.html 221 249 ...   (working aid; line numbers from OCR are not authoritative)"""
import re, sys, html
path, pages = sys.argv[1], [int(x) for x in sys.argv[2:]]
want = {p + 35: p for p in pages}
txt = open(path, encoding='utf-8').read()
for m in re.finditer(r'<div class="ocr_page" id="page_(\d+)"', txt):
    n = int(m.group(1))
    if n not in want: continue
    end = txt.find('<div class="ocr_page"', m.end()); end = len(txt) if end < 0 else end
    seg = txt[m.end():end]
    lines = []
    for lm in re.finditer(r'<span class="ocr_line" id="[^"]+" title="bbox (\d+) (\d+) (\d+) (\d+)[^"]*">(.*?)</span>\s*(?=<span class="ocr_line"|</p>)', seg, re.S):
        x0, y0, x1, y1 = map(int, lm.groups()[:4])
        words = re.findall(r'>([^<]*)</span>', lm.group(5))
        lines.append((x0, y0, x1, y1, html.unescape(' '.join(w for w in words if w.strip()))))
    xs = sorted(l[0] for l in lines if len(l[4]) > 15); gaps = max((xs[i+1]-xs[i], i) for i in range(len(xs)-1)); mid = (xs[gaps[1]] + xs[gaps[1]+1]) // 2
    NA = 39
    for col, sel in (('a', [l for l in lines if l[0] < mid]), ('b', [l for l in lines if l[0] >= mid])):
        sel.sort(key=lambda l: l[1])
        body = [l for l in sel if len(l[4]) > 12]
        ds = sorted(b[1]-a[1] for a, b in zip(body, body[1:]) if 105 < b[1]-a[1] < 150)
        pitch = ds[len(ds)//2] if ds else 126.5
        # line 1 = first body line whose predecessor gap is not a header gap; anchor on the body line closest to the top
        top = body[0][1]
        base = 0 if col == 'a' else NA
        print(f'== page {want[n]} col {col} pitch {pitch} top {top}')
        for l in sel:
            est = base + round((l[1] - top) / pitch) + 1
            print(f'{est:3d} y{l[1]:5d} {l[4][:70]}')
        if col == 'a': NA = round((body[-1][1] - top) / pitch) + 1

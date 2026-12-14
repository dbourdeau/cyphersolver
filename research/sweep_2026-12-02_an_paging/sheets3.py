"""sheets3.py <set> : ALL unique unseen pages in scan order (unit, page), 20 per sheet (5x4, 256 px) -> <set>/full/fNNNN.jpg + <set>/full/index.tsv (sheet, unit, page, date, win). Marks pages seen."""
import sys, os, json
from PIL import Image, ImageDraw, ImageOps
d = sys.argv[1]
res = json.load(open(os.path.join(d, "res.json"), encoding="utf8"))
seenf = os.path.join(d, "seen.txt"); seen = set(open(seenf).read().split()) if os.path.exists(seenf) else set()
rows = []; md5s = set()
for l in open(os.path.join(d, "win.tsv")):
    u, f, m, win, tail, tot, frac = l.rstrip("\n").split("\t")[:7]
    if m == "ERR" or m in md5s: continue
    md5s.add(m)
    if (u + "/" + f) in seen: continue
    rows.append((u, f, int(win), int(tail)))
rows.sort(key=lambda r: (res[r[0]].get("date", ""), r[0], r[1]) if False else (r[0], r[1]))
os.makedirs(os.path.join(d, "full"), exist_ok=True)
W = 256; idx = open(os.path.join(d, "full", "index.tsv"), "w")
for s in range(0, len(rows), 20):
    grp = rows[s:s + 20]; ims = []
    for u, f, win, tail in grp:
        im = Image.open(os.path.join(d, "img", u, f)).convert("L"); im = ImageOps.autocontrast(im, cutoff=1)
        h = int(im.height * W / im.width); im = im.resize((W, h)).convert("RGB")
        dr = ImageDraw.Draw(im); dr.rectangle([0, 0, 200, 12], fill="white")
        dr.text((3, 1), "%s %s %s" % (u, f[1:4], res[u].get("date", "")[:12]), fill="red"); ims.append(im)
        idx.write("f%04d\t%s\t%s\t%s\t%d\n" % (s // 20, u, f, res[u].get("date", ""), win))
    H = max(i.height for i in ims); n = (len(ims) + 4) // 5
    S = Image.new("RGB", (W * 5, H * n), "white")
    for j, i in enumerate(ims): S.paste(i, ((j % 5) * W, (j // 5) * H))
    S.save(os.path.join(d, "full", "f%04d.jpg" % (s // 20)), quality=76)
idx.close()
with open(seenf, "a") as fo:
    for r in rows: fo.write(r[0] + "/" + r[1] + chr(10))
print(d, len(rows), "pages", (len(rows) + 19) // 20, "sheets")

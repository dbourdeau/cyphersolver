"""sheets2.py <set> <start> <count> [key=win|tail] : contact sheets (5 cols x 4 rows, 256 px) ranked by win.tsv, md5-deduped, skipping seen.txt."""
import sys, os, json
from PIL import Image, ImageDraw, ImageOps
d = sys.argv[1]; start = int(sys.argv[2]); count = int(sys.argv[3]); key = sys.argv[4] if len(sys.argv) > 4 else "win"
res = json.load(open(os.path.join(d, "res.json"), encoding="utf8"))
seenf = os.path.join(d, "seen.txt"); seen = set(open(seenf).read().split()) if os.path.exists(seenf) else set()
rows = []; md5seen = set()
for l in open(os.path.join(d, "win.tsv")):
    u, f, md5, win, tail, tot, frac, *_ = l.rstrip("\n").split("\t"); rows.append((u, f, md5, int(win), int(tail), int(tot), float(frac)))
rows = [r for r in rows if r[3] >= 0]
idx = 3 if key == "win" else 4
rows.sort(key=lambda r: -r[idx])
uniq = []
for r in rows:
    if r[2] in md5seen: continue
    md5seen.add(r[2])
    if (r[0] + "/" + r[1]) in seen: continue
    uniq.append(r)
sel = uniq[start:start + count]
with open(seenf, "a") as fo:
    for r in sel: fo.write(r[0] + "/" + r[1] + chr(10))
W = 256; ims = []
for u, f, md5, win, tail, tot, frac in sel:
    im = Image.open(os.path.join(d, "img", u, f)).convert("L"); im = ImageOps.autocontrast(im, cutoff=1)
    h = int(im.height * W / im.width); im = im.resize((W, h)).convert("RGB")
    dr = ImageDraw.Draw(im); dr.rectangle([0, 0, 235, 24], fill="white")
    dr.text((3, 1), "%s %s %s" % (u, f[1:4], res.get(u, {}).get("date", "")[:14]), fill="red"); dr.text((3, 12), "win=%d tail=%d tot=%d" % (win, tail, tot), fill="blue"); ims.append(im)
os.makedirs(os.path.join(d, "sheets"), exist_ok=True)
for s in range(0, len(ims), 20):
    grp = ims[s:s + 20]; H = max(i.height for i in grp); n = (len(grp) + 4) // 5
    S = Image.new("RGB", (W * 5, H * n), "white")
    for j, i in enumerate(grp): S.paste(i, ((j % 5) * W, (j // 5) * H))
    out = os.path.join(d, "sheets", "w%s%04d.jpg" % (key[0], start + s)); S.save(out, quality=78); print(out, S.size)

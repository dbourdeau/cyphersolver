"""sheets.py <setdir> <start> <count> [cols] : contact sheets of the top-ranked pages (rank = max of run-rank and glyph-rank), 400 px wide,
label = unit id, page, date, k, run. Writes setdir/sheets/sNNNN.jpg, prints the index."""
import sys, os, json
from PIL import Image, ImageDraw, ImageOps
d = sys.argv[1]; start = int(sys.argv[2]); count = int(sys.argv[3]); cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4
res = json.load(open(os.path.join(d, "res.json"), encoding="utf8"))
rows = []
for l in open(os.path.join(d, "scores.tsv")):
    u, f, k, rm, r20, run, best = l.rstrip("\n").split("\t"); rows.append((u, f, int(k), int(rm), int(r20), int(run), int(best)))
rows = [r for r in rows if r[2] >= 0]
rk = {}
for key, idx in (("k", 2), ("run", 5)):
    for i, r in enumerate(sorted(rows, key=lambda r: -r[idx])): rk[(r[0], r[1], key)] = i
mode = os.environ.get("RANK", "run")
if mode == "run": rows.sort(key=lambda r: rk[(r[0], r[1], "run")])
else: rows.sort(key=lambda r: min(rk[(r[0], r[1], "k")] * 1.5, rk[(r[0], r[1], "run")]))
seenf = os.path.join(d, "seen.txt")
seen = set(open(seenf).read().split()) if os.path.exists(seenf) else set()
rows = [r for r in rows if (r[0] + "/" + r[1]) not in seen]
sel = rows[start:start + count]
with open(seenf, "a") as fo:
    for r in sel: fo.write(r[0] + "/" + r[1] + chr(10))
W = int(os.environ.get("W", 400)); ims = []
for u, f, k, rm, r20, run, best in sel:
    im = Image.open(os.path.join(d, "img", u, f)).convert("L"); im = ImageOps.autocontrast(im, cutoff=1)
    h = int(im.height * W / im.width); im = im.resize((W, h)).convert("RGB")
    dr = ImageDraw.Draw(im); dr.rectangle([0, 0, 230, 24], fill="white")
    r = res.get(u, {}); dr.text((3, 1), "%s %s %s" % (u, f[1:4], r.get("date", "")[:14]), fill="red"); dr.text((3, 12), "k=%d run=%d best=%d" % (k, run, best), fill="blue"); ims.append(im)
os.makedirs(os.path.join(d, "sheets"), exist_ok=True)
per = cols * int(os.environ.get("ROWS", 2))
for s in range(0, len(ims), per):
    grp = ims[s:s + per]; H = max(i.height for i in grp); n = (len(grp) + cols - 1) // cols
    S = Image.new("RGB", (W * cols, H * n), "white")
    for j, i in enumerate(grp): S.paste(i, ((j % cols) * W, (j // cols) * H))
    out = os.path.join(d, "sheets", "%s%04d.jpg" % (os.environ.get("PFX", "s"), start + s)); S.save(out, quality=78); print(out, S.size, [(a[0], a[1]) for a in sel[s:s + per]])

"""sign_P.py <P folder> <sheet> <page:L:tok_index[:label]> ... : crop the neighbourhood of one sign at full resolution (sign_M.py logic).
x of token i = left + (units before i + 0.5) / total units x (right - left); left/right = ink extent of the line band (centre +-70 px,
grey < 110, inside the frame rules, 14 px clear); units: sign 1.0, ',' 0.55, '=' / '=?' 0.5, '.' ';' ':' 0.4, {clear} 0.5 per letter.
Crop = +-W units (env W, default 2.4) around it, band +-95 px (env BH); a red tick marks the estimated centre. Saved
crops/crop_p<page>_<L>_t<i>[_label].png, region in crops/regions.tsv; sheet crops/s_<sheet>.jpg (SC default 0.8, row width env RW
default 1500) captioned with the window's tokens, target in [ ]. Env DX='page:L:i:dx ...' shifts a crop by dx px."""
import sys, json, os, re, numpy as np
from PIL import Image, ImageDraw
W = sys.argv[1]; C = json.load(open(f"{W}/config.json")); P = C["P"]
PG = {p: s for p, s, _ in C["pages"]}
M = json.load(open(f"{W}/linemap.json")); sc = float(os.environ.get("SC", "0.8")); Wn = float(os.environ.get("W", "2.4"))
BH = int(os.environ.get("BH", "95")); RW = int(os.environ.get("RW", "1500"))
TOK = re.compile(r"\{[^}]*\}|\[[^\]]*\]|\S+")
B = {}
for l in open(f"{W}/ref/BLIND_{P}_pass1.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 2: B[(f[0], f[1])] = TOK.findall(f[2])
DX = {}
for o in os.environ.get("DX", "").split():
    p, L, i, d = o.split(":"); DX[(p, L, int(i))] = int(d)
def U(t):
    if t.startswith("{"): return 0.5 * len(re.sub(r"[^A-Za-z]", "", t))
    return 0.55 if t == "," else 0.5 if t.startswith("=") else 0.4 if t in ".;:" else 1.0
arr, rgb, tiles = {}, {}, []
for spec in sys.argv[3:]:
    f = spec.split(":"); page, L, i = f[0], f[1], int(f[2]); lab = f[3] if len(f) > 3 else ""
    s = PG[page]; m = M[s]; y = m["centres"][int(L[1:]) - 1]
    if s not in arr:
        rgb[s] = Image.open(f"{W}/img/full{s}.jpg").convert("RGB"); arr[s] = np.asarray(rgb[s].convert("L"), dtype=np.float32)
    fl, fr = m["frame"]; col = (arr[s][y - 70:y + 70, fl + 14:fr - 14] < 110).sum(axis=0) > 2
    ink = np.where(col)[0]; left, right = fl + 14 + ink[0], fl + 14 + ink[-1]
    toks = B[(page, L)]; u = [U(t) for t in toks]; tot = sum(u); pu = sum(u[:i]) + u[i] / 2
    per = (right - left) / tot; xc = left + pu * per + DX.get((page, L, i), 0)
    a, b = int(xc - Wn * per), int(xc + Wn * per)
    c = rgb[s].crop((a, y - BH, b, y + BH)); d = ImageDraw.Draw(c); xm = int(xc - a)
    d.line([(xm, 2 * BH - 12), (xm, 2 * BH - 1)], fill=(255, 0, 0), width=3)
    fn = f"crops/crop_p{page}_{L}_t{i}" + (f"_{lab}" if lab else "") + ".png"; c.save(f"{W}/{fn}")
    open(f"{W}/crops/regions.tsv", "a").write(f"{fn}\t{s}\t{a},{y-BH},{b-a},{2*BH}\n")
    j0, j1 = max(0, i - 3), min(len(toks), i + 4)
    cap = " ".join(f"[{toks[k]}]" if k == i else toks[k] for k in range(j0, j1))
    v = c.resize((int(c.width * sc), int(c.height * sc))); T = Image.new("RGB", (max(v.width, 260), v.height + 14), "white")
    T.paste(v, (0, 14)); ImageDraw.Draw(T).text((2, 2), f"{page}{L}t{i} {lab}: {cap}"[:70], fill="red"); tiles.append(T)
rows, row, wd = [], [], 0
for t in tiles:
    if wd + t.width > RW and row: rows.append(row); row, wd = [], 0
    row.append(t); wd += t.width + 10
rows.append(row)
H = sum(max(t.height for t in r) + 6 for r in rows); Wd = max(sum(t.width + 10 for t in r) for r in rows)
S = Image.new("RGB", (Wd, H), "white"); yy = 0
for r in rows:
    x = 0
    for t in r: S.paste(t, (x, yy)); x += t.width + 10
    yy += max(t.height for t in r) + 6
S.save(f"{W}/crops/s_{sys.argv[2]}.jpg", quality=88); print(sys.argv[2], S.size, len(tiles))

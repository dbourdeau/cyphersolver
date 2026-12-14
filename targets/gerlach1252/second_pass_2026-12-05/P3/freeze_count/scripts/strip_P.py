"""strip_P.py <P folder> <out.jpg> <scan:line_no[:dy]> ... : full-width strip of a text line (frame rules -40/+40 px, centre +-75),
scaled by env SC (default 0.45), captioned with the BLIND tokens of that line (first 14). Line check: does the strip show those signs?"""
import sys, json, os
from PIL import Image, ImageDraw
W = sys.argv[1]; C = json.load(open(f"{W}/config.json")); P = C["P"]; M = json.load(open(f"{W}/linemap.json"))
sc = float(os.environ.get("SC", "0.45"))
B = {}
for l in open(f"{W}/ref/BLIND_{P}_pass1.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 2: B[(f[0], f[1])] = f[2]
tiles, cache = [], {}
for sp in sys.argv[3:]:
    f = sp.split(":"); s, n = f[0], int(f[1]); dy = int(f[2]) if len(f) > 2 else 0
    m = M[s]; y = m["centres"][n - 1] + dy; l, r = m["frame"]
    if s not in cache: cache[s] = Image.open(f"{W}/img/full{s}.jpg").convert("RGB")
    c = cache[s].crop((l - 40, y - 75, r + 40, y + 75)); c = c.resize((int(c.width * sc), int(c.height * sc)))
    T = Image.new("RGB", (c.width, c.height + 16), "white"); T.paste(c, (0, 16))
    toks = B.get((m["page"], f"L{n:02d}"), "(no BLIND line)").split()
    ImageDraw.Draw(T).text((3, 2), f"{s} p.{m['page']} L{n:02d} y={y}: " + " ".join(toks[:16]), fill="red"); tiles.append(T)
H = sum(t.height + 4 for t in tiles); Wd = max(t.width for t in tiles); S = Image.new("RGB", (Wd, H), "white"); yy = 0
for t in tiles: S.paste(t, (0, yy)); yy += t.height + 4
S.save(sys.argv[2], quality=85); print(S.size)

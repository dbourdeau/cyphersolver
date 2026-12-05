"""linemap_P.py <P folder> [scan ...]: frame rules and text-line centres per scan (the linemap_M.py logic, generalised).
Frame rules: the darkest column (mean grey over rows 1200-4000) in fixed windows; even (verso) pages left 850-1250 / right 2650-3050,
odd (recto) pages left 300-650 / right 2100-2450 (the inner frame rule, never the page edge; batch M lesson). Top/bottom rules: darkest
rows in 450-900 and 4200-4700 inside the frame. Line centres: peaks of the ink profile (grey < 110, 41-row box filter, min gap 85)
between the top and bottom rules (each 40 px clear). Writes linemap.json {scan: {frame, top, bottom, centres, n_blind, page}}.
Existing entries are kept unless the scan is named; 'fix' entries in linemap_fix.json (scan: {centres: [...]}) override."""
import sys, json, os, re, numpy as np
from PIL import Image
W = sys.argv[1]; C = json.load(open(f"{W}/config.json")); P = C["P"]
N = {}
for l in open(f"{W}/ref/BLIND_{P}_pass1.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 2: N[f[0]] = N.get(f[0], 0) + 1
out = json.load(open(f"{W}/linemap.json")) if os.path.exists(f"{W}/linemap.json") else {}
only = sys.argv[2:]
for pg, s, src in C["pages"]:
    if only and s not in only: continue
    a = np.asarray(Image.open(f"{W}/img/full{s}.jpg").convert("L"), dtype=np.float32); H, Wd = a.shape
    num = int(re.match(r"\d+", pg).group()); even = num % 2 == 0
    colm = a[1200:4000].mean(axis=0)
    lw, rw = ((850, 1250), (2650, 3050)) if even else ((300, 650), (2100, 2450))
    fl = lw[0] + int(np.argmin(colm[lw[0]:lw[1]])); fr = rw[0] + int(np.argmin(colm[rw[0]:min(rw[1], Wd)]))
    rowm = a[:, fl + 20:fr - 20].mean(axis=1)
    top = 450 + int(np.argmin(rowm[450:900])); bot = 4200 + int(np.argmin(rowm[4200:4700]))
    prof = (a[:, fl + 14:fr - 14] < 110).sum(axis=1).astype(float)
    sm = np.convolve(prof, np.ones(41) / 41, mode="same")
    lo, hi = top + 40, bot - 40; thr = sm[lo:hi].max() * .10; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 85:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    out[s] = {"page": pg, "frame": [fl, fr], "top": top, "bottom": bot, "centres": pk, "n_blind": N[pg]}
fix = json.load(open(f"{W}/linemap_fix.json")) if os.path.exists(f"{W}/linemap_fix.json") else {}
for s, v in fix.items():
    if s in out: out[s].update(v); out[s]["fixed"] = True
json.dump(out, open(f"{W}/linemap.json", "w"))
for s in sorted(out):
    m = out[s]; print(s, m["page"], "frame", m["frame"], "top/bot", m["top"], m["bottom"], "lines", len(m["centres"]), "blind", m["n_blind"],
                      "OK" if len(m["centres"]) == m["n_blind"] else "DIFF", "fixed" if m.get("fixed") else "", "first", m["centres"][:2], "last", m["centres"][-1:])

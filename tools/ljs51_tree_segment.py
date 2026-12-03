"""Cut the tree script on Penn LJS 51 f. 63v (image 0084_0131, lines 8-12) into one box per tree.

    python tools/ljs51_tree_segment.py --images output/ljs51 [--signs signs_v3] [--check]

The general segmenter cannot separate the trees: each word's trees stand on one shared ground line, so they are one
ink piece. Two anchors find them instead. (1) Trunks: for every column of a tree row, the longest unbroken vertical
run of black ink (red glosses excluded, small gaps closed); trunks are its peaks. (2) The red letter written over
every tree (red/green >= 1.33, in the band between the previous row's ground line and this row's tree tops): a red
letter with no trunk within 38 px marks a small tree whose trunk is too short to show. Peaks right of the last red
letter of the row are the marginal naskh and are dropped. A tree is the ink between the midpoints to its neighbouring
trees, from the top of the row down to the ground line. The couplet has 79 trees, one per letter of the compiler's
plaintext (targets/ljs51corpus/keys/f63v_trees.json; docs/ljs51-tree-script.html counts 79 trees); the cut must
find exactly 79 or nothing is written (found 15, 19, 16, 14, 15 per row, 30 Nov 2026; the tree-script page's own
row/tree numbering agrees for 19 of its 23 specimens, the other four being glosses that differ from the plaintext
record, not position errors). In reading order (right to left, rows top to bottom) tree n carries letter n.
Writes the tree boxes into <images>/<signs>/0131/lines.json and index.json, with crops re-cut from the master with
the red glosses whitened out. Run it after tools/ljs51_resegment.py, which rewrites that folder.
--check draws the cuts to <images>/trees_check.jpg instead.
"""
import argparse, json, sys
from collections import Counter
from pathlib import Path
import numpy as np, cv2

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "targets" / "ljs51corpus"
sys.path.insert(0, str(CORPUS))
import segment as SEG  # noqa: E402

IMAGE, LINES = 131, range(8, 13)


def trees(rgb, lines):
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.int16)
    r = rgb.astype(np.int16)
    redness = r[..., 0] - (r[..., 1] + r[..., 2]) // 2
    bg = cv2.GaussianBlur(cv2.morphologyEx(g.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)), (0, 0), 20).astype(np.int16)
    raw = ((bg - g) > 45) & (redness < 20)
    ink = cv2.morphologyEx(raw.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 3), np.uint8)) > 0
    out = {}
    prev = lines[min(LINES) - 1]["y1"] - 20 if min(LINES) - 1 in lines else lines[min(LINES)]["y0"] - 120
    for i in LINES:
        l = lines[i]
        x0, x1 = l["x0"] - 40, l["x1"] + 40
        lower = [(ink[y, x0:x1].sum(), y) for y in range(l["y0"], l["y1"]) if y > l["y0"] + (l["y1"] - l["y0"]) * 0.45]
        base = max(lower)[1]
        H = int((base - l["y0"]) * 0.95)
        top = base - H
        band = ink[top:base - 10, x0:x1]
        run = np.zeros(band.shape[1])
        for x in range(band.shape[1]):
            d = np.diff(np.concatenate([[0], band[:, x].astype(np.int8), [0]]))
            s, e = np.where(d == 1)[0], np.where(d == -1)[0]
            run[x] = (e - s).max() if len(s) else 0
        sm = np.convolve(run, np.ones(3) / 3, "same")
        pk = []
        for x in range(1, len(sm) - 1):
            if sm[x] >= 0.3 * H and sm[x] >= sm[x - 1] and sm[x] >= sm[x + 1]:
                if pk and x - pk[-1][0] < 45:
                    if sm[x] > pk[-1][1]:
                        pk[-1] = (x, sm[x])
                else:
                    pk.append((x, sm[x]))
        # a trunk stands on the ground line: ink at its foot within a few rows of the baseline
        foot = ink[base - 8:base + 9, :].any(0)
        xs = [x0 + p for p, _ in pk if foot[max(0, x0 + p - 25):x0 + p + 26].any()]
        # the ground line ends at the last tree: drop peaks beyond its rightmost run
        gl = np.where(ink[base - 6:base + 7, x0:x1].any(0))[0]
        right = x0 + gl.max() + 30 if len(gl) else x1
        xs = [x for x in xs if x <= right]
        # red letters over the trees: one per tree
        red = ((r[..., 0] - (r[..., 1] + r[..., 2]) // 2) > 25) & (r[..., 0] * 3 > r[..., 1] * 4)
        red = cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        ra, rb = prev + 5, prev + int((base - prev) * 0.55)
        n, lab, st, cen = cv2.connectedComponentsWithStats(red[ra:rb, x0:x1])
        comps = sorted([(int(cen[k][0]) + x0, int(st[k][4])) for k in range(1, n) if st[k][4] >= 20])
        groups = []
        for c in comps:
            if groups and c[0] - groups[-1][-1][0] < 30:
                groups[-1].append(c)
            else:
                groups.append([c])
        rx = [int(np.average([c[0] for c in g], weights=[c[1] for c in g])) for g in groups if sum(c[1] for c in g) >= 70]
        prev = base
        if rx:
            xs = [x for x in xs if x <= max(rx) + 60]
            xs = sorted(xs + [x for x in rx if min((abs(x - t) for t in xs), default=999) > 38])
        cuts = [xs[0] - (xs[1] - xs[0]) // 2] + [(a + b) // 2 for a, b in zip(xs, xs[1:])] + [xs[-1] + (xs[-1] - xs[-2]) // 2]
        boxes = []
        for a, b in zip(cuts, cuts[1:]):
            sub = ink[top:base + 8, a:b]
            ys, xx = np.nonzero(sub)
            boxes.append([a + int(xx.min()), top + int(ys.min()), a + int(xx.max()) + 1, top + int(ys.max()) + 1] if len(xx) else [a, top, b, base])
        out[i] = dict(trunks=xs, boxes=boxes[::-1], base=base, top=top)     # right to left, the reading order
    out["_ink"] = raw          # the crops show the ink as written (the closed mask only finds the trunks)
    return out, redness


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--signs", default="signs_v3")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    SEG.MASTER = str(a.images / "master")
    d = a.images / a.signs / f"{IMAGE:04d}"
    page = json.loads((d / "lines.json").read_text(encoding="utf-8"))
    lines = {l["index"]: l for l in page["lines"]}
    rgb = SEG.load_rgb(IMAGE)
    found, redness = trees(rgb, lines)
    plain = json.loads((CORPUS / "keys" / "f63v_trees.json").read_text(encoding="utf-8"))["plaintext"]
    counts = {i: len(found[i]["boxes"]) for i in LINES}
    print("trees found per line:", counts, "total", sum(counts.values()), "letters", len(plain))
    ok = sum(counts.values()) == len(plain)
    if a.check or not ok:
        from PIL import Image, ImageDraw
        im = Image.fromarray(rgb); dr = ImageDraw.Draw(im)
        for i in LINES:
            for n, b in enumerate(found[i]["boxes"]):
                dr.rectangle(b, outline=(0, 160, 0), width=3); dr.text((b[0] + 3, b[3] + 2), str(n + 1), fill=(0, 0, 200))
        im.crop((60, 1420, 1800, 2400)).save(a.images / "trees_check.jpg", quality=85)
        if not ok:
            print("tree count differs from the plaintext: nothing written; see", a.images / "trees_check.jpg")
            return
    # crops from the ink mask, black on white: stains and red glosses left out (the trees' ink is brown and uneven)
    g = np.where(found["_ink"], 30, 250).astype(np.uint8)
    for i in LINES:
        L = lines[i]
        L["items"] = [dict(kind="sign", box=b, joined=["tree"]) for b in found[i]["boxes"]]
        L["kind"] = "cipher"; L["n_signs"] = len(L["items"]); L["n_dividers"] = 0
        L["trees"] = True
    index = [r for r in json.loads((d / "index.json").read_text(encoding="utf-8")) if r["line"] not in LINES]
    for f in d.glob("*.png"):
        if int(f.name.split("_")[0]) in LINES:
            f.unlink()
    for i in LINES:
        for k, it in enumerate(lines[i]["items"]):
            name = "%02d_%d.png" % (i, k + 1)
            cv2.imwrite(str(d / name), SEG.norm_crop(g, it["box"]))
            index.append(dict(file=name, image=IMAGE, line=i, pos=k + 1, kind="sign", box=it["box"], red=[], merged=False, joined=["tree"], how=None))
    (d / "index.json").write_text(json.dumps(index), encoding="utf-8")
    (d / "lines.json").write_text(json.dumps(page, default=int), encoding="utf-8")
    print("written:", sum(counts.values()), "trees")


if __name__ == "__main__":
    main()

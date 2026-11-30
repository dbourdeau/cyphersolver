"""Re-segment the signs of every transcribed LJS 51 cipher line, guided by its transcription.

    python tools/ljs51_resegment.py --images output/ljs51 [--pages 35,36] [--out output/ljs51/signs_v3]

The segmenter (targets/ljs51corpus/segment.py, export in output/ljs51/signs_v2) cuts signs from ink pieces by rule.
Its errors (checked on sample lines, 30 Nov 2026): a dotted divider broken into its dots and a stem boxed as a sign;
one sign cut into stacked or overlapping pieces; two touching signs in one box; specks and tails boxed as signs.

For each cipher line that a chain's transcription (targets/ljs51corpus/keys_eye/<chain>.json) covers, this script
1. takes the black-ink pieces of the line from the master TIFF (segment.make_ink), groups pieces that overlap in x
   (stacked parts of one sign) and attaches dots to their nearest neighbour; a group with a divider stem
   (segment.is_stem) and dots, or a fused stem, is a divider;
2. aligns these units with the transcription's tokens (sign labels and '|' dividers) by dynamic programming that may
   take one unit for one sign, merge two adjacent units into one sign, split one wide unit into two signs at its
   thinnest column, match a divider, or skip a unit or a token; a sign is scored by how much its crop looks like
   that label's average glyph in the chain (HOG features, centroids from the lines whose sign count already matched);
3. keeps the new segmentation only if it scores better than the segmenter's own boxes under the same scoring, and
   (by default) only on the lines listed in targets/ljs51corpus/reseg_accepted.json, which two reviewers judged
   better on before/after sheets (tools/ljs51_reseg_review.py): 75 of 146 candidates; 51 were judged worse
   (adjacent signs merged, dividers swallowed or turned into signs), so the rest keep the segmenter's boxes.
Lines with no transcription keep the segmenter's boxes. On every cipher line, an ink piece or item that is more than
half red-gloss ink (red/green >= 1.33; the glosses are not cipher) is dropped, and every other box that holds some
is shrunk to its other ink. Brown ink (faded cipher, hole rims) is kept: colour cannot separate the two. Output: <out>/<image>/lines.json and index.json in the
signs_v2 format, with every crop re-cut from the master (segment.norm_crop) so features are consistent; a line
that changed carries "reseg": {"from": n_signs_before, "score_gain": ...}. Then build the viewer data from <out>:
    python tools/build_ljs51_viewer_data.py --images output/ljs51 --signs signs_v3
    python tools/build_ljs51_viewer_analysis.py --images output/ljs51 --signs signs_v3
"""
import argparse, json, re, sys
from pathlib import Path
import numpy as np, cv2

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "targets" / "ljs51corpus"
BOOK = ROOT / "docs" / "ljs51-book"
sys.path.insert(0, str(CORPUS))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import segment as SEG                                           # noqa: E402
from build_ljs51_viewer_analysis import tokens, page_ids, chain_pages   # noqa: E402

GAP_T, GAP_U, GAP_SPECK, NEG = -0.3, -0.3, -0.04, -1e9


def hog_of(crop):
    from skimage.feature import hog
    a = 1 - crop.astype(float) / 255
    v = hog(a, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2))
    return v / (np.linalg.norm(v) + 1e-9)


class Page:
    def __init__(self, n, images):
        self.n = n
        rgb = SEG.load_rgb(n)
        self.g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        self.blk, _, _ = SEG.make_ink(rgb)
        # red-gloss ink: pale red glosses pass the segmenter's red test and count as black ink. Measured on glosses,
        # holes and faded cipher (30 Nov 2026): gloss ink has red/green >= 1.39 (median) and redness 28-42; faded
        # iron-gall cipher ink and the brown rims of holes both sit at red/green 1.12-1.29, so they cannot be told
        # apart by colour and are both kept (dropping brown ink removed a real three-dot sign on f. 42r).
        r = rgb.astype(np.int16)
        self.red = ((r[..., 0] - (r[..., 1] + r[..., 2]) // 2) > 25) & (r[..., 0] * 3 > r[..., 1] * 4)
        self.lines = json.loads((images / "signs_v2" / f"{n:04d}" / "lines.json").read_text(encoding="utf-8"))
        self.fc = {}

    def feat(self, b):
        b = tuple(int(v) for v in b)
        if b not in self.fc:
            self.fc[b] = hog_of(SEG.norm_crop(self.g, b))
        return self.fc[b]

    def red_share(self, b):
        x0, y0, x1, y1 = [int(v) for v in b]
        m = self.blk[y0:y1, x0:x1] > 0
        return float(self.red[y0:y1, x0:x1][m].mean()) if m.sum() >= 20 else 0.0

    def tight(self, b, black_only=False):
        x0, y0, x1, y1 = [int(v) for v in b]
        m = self.blk[y0:y1, x0:x1] > 0
        if black_only:
            m = m & ~self.red[y0:y1, x0:x1]
        ys, xs = np.nonzero(m)
        if not len(xs):
            return [x0, y0, x1, y1]
        return [x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()) + 1, y0 + int(ys.max()) + 1]

    def units(self, line, u, uw, band):
        """Ink pieces of a line grouped into sign / divider units, right to left. band = (top, bottom) of the
        line's signs: a piece counts only if its vertical centre lies in it."""
        x0, y0, x1, y1 = line["x0"] - 20, line["y0"], line["x1"] + 20, line["y1"]
        x0, y0 = max(0, x0), max(0, y0)
        sub = self.blk[y0:y1, x0:x1]
        nl, lab, st, _ = cv2.connectedComponentsWithStats(sub, connectivity=8)
        ps = []
        for i in range(1, nl):
            x, y, w, h, a = [int(v) for v in st[i]]
            if a < SEG.P["speck_area"]:
                continue
            if self.red[y0:y1, x0:x1][lab == i].mean() > 0.5:      # a red gloss
                continue
            cy = y0 + y + h / 2
            small_piece = a <= SEG.P["dot_max_area"] and w < 0.45 * uw and h < 0.45 * u
            # bodies must sit in the line's band; a divider's dots stand above its stem, so dots get 0.6 u more room
            if not (band[0] - (0.6 * u if small_piece else 0)) <= cy <= band[1]:
                continue
            ps.append(dict(id=i, x=x, y=y, w=w, h=h, area=a, cx=x + w / 2))
        if not ps:
            return []
        small = lambda p: p["area"] <= SEG.P["dot_max_area"] and p["w"] < 0.45 * uw and p["h"] < 0.45 * u
        bodies = [p for p in ps if not small(p)]
        dots = [p for p in ps if small(p)]
        # stacked parts of one sign: x-overlap of at least half the narrower piece
        groups = [[p] for p in sorted(bodies, key=lambda p: -p["cx"])]
        merged = True
        while merged:
            merged = False
            for a_ in range(len(groups)):
                for b_ in range(a_ + 1, len(groups)):
                    A = [min(p["x"] for p in groups[a_]), max(p["x"] + p["w"] for p in groups[a_])]
                    Bx = [min(p["x"] for p in groups[b_]), max(p["x"] + p["w"] for p in groups[b_])]
                    ov = min(A[1], Bx[1]) - max(A[0], Bx[0])
                    if ov >= 0.5 * min(A[1] - A[0], Bx[1] - Bx[0]):
                        groups[a_] += groups.pop(b_); merged = True; break
                if merged:
                    break
        # a divider's dots belong to its stem: dots above the middle of a thin stem, within half a sign width of it,
        # join the stem first; other dots join the nearest group horizontally (within 0.4 sign widths)
        stems = [gi for gi, gr in enumerate(groups) if any(SEG.is_stem(p, lab, u=u) for p in gr)]
        loose = []
        rest = []
        for d in dots:
            best, bd = None, 0.5 * uw
            for gi in stems:
                gr = groups[gi]
                gx0, gx1 = min(p["x"] for p in gr), max(p["x"] + p["w"] for p in gr)
                gmid = (min(p["y"] for p in gr) + max(p["y"] + p["h"] for p in gr)) / 2
                dist = max(0, gx0 - (d["x"] + d["w"]), d["x"] - gx1)
                if dist <= bd and d["y"] + d["h"] / 2 <= gmid:
                    best, bd = gi, dist
            (groups[best].append(d) if best is not None else rest.append(d))
        for d in rest:
            best, bd = None, 0.4 * uw
            for gi, gr in enumerate(groups):
                gx0, gx1 = min(p["x"] for p in gr), max(p["x"] + p["w"] for p in gr)
                dist = max(0, gx0 - (d["x"] + d["w"]), d["x"] - gx1)
                if dist <= bd:
                    best, bd = gi, dist
            (groups[best].append(d) if best is not None else loose.append(d))
        # loose dots next to each other form a group (a divider's dots whose stem is a separate group nearby)
        for d in sorted(loose, key=lambda p: -p["cx"]):
            for gr in groups:
                if all(small(p) for p in gr) and min(abs(p["cx"] - d["cx"]) for p in gr) < 0.35 * uw:
                    gr.append(d); break
            else:
                groups.append([d])
        out = []
        for gr in groups:
            bx = [min(p["x"] for p in gr) + x0, min(p["y"] for p in gr) + y0,
                  max(p["x"] + p["w"] for p in gr) + x0, max(p["y"] + p["h"] for p in gr) + y0]
            stem = None
            for p in gr:
                if not small(p):
                    s = SEG.is_stem(p, lab, u=u)
                    stem = stem or s
            ndots = sum(1 for p in gr if small(p))
            dotsonly = all(small(p) for p in gr)
            wide = bx[2] - bx[0] > 0.75 * uw
            kind = "divider" if ((stem == "thin" and ndots >= 1) or stem == "fused") and not wide else "sign"
            area = sum(p["area"] for p in gr)
            out.append(dict(box=bx, kind=kind, dotsonly=dotsonly, stem=bool(stem) and not wide, area=area))
        # a divider's dots standing alone just beside a stem unit: join them
        out.sort(key=lambda it: -(it["box"][0] + it["box"][2]) / 2)
        res = []
        for it in out:
            if res and it["dotsonly"] and res[-1]["stem"] and res[-1]["kind"] == "sign" and res[-1]["box"][0] - it["box"][2] < 0.35 * uw:
                prev = res[-1]; prev["box"] = [min(prev["box"][0], it["box"][0]), min(prev["box"][1], it["box"][1]),
                                              max(prev["box"][2], it["box"][2]), max(prev["box"][3], it["box"][3])]
                prev["kind"] = "divider"; continue
            if res and res[-1]["dotsonly"] and it["stem"] and it["kind"] == "sign" and it["box"][0] - res[-1]["box"][2] < 0.35 * uw:
                d = res.pop(); it["box"] = [min(d["box"][0], it["box"][0]), min(d["box"][1], it["box"][1]),
                                            max(d["box"][2], it["box"][2]), max(d["box"][3], it["box"][3])]
                it["kind"] = "divider"
            res.append(it)
        return res

    def split(self, b):
        """Cut a wide box into two at its thinnest ink column in the middle 30-70 %."""
        x0, y0, x1, y1 = [int(v) for v in b]
        prof = self.blk[y0:y1, x0:x1].sum(0)
        lo, hi = int(0.3 * len(prof)), int(0.7 * len(prof))
        if hi - lo < 2:
            return None
        c = lo + int(np.argmin(prof[lo:hi]))
        right, left = self.tight([x0 + c, y0, x1, y1]), self.tight([x0, y0, x0 + c, y1])
        return right, left                                    # right to left


def segment_line(pg, line, tr, chain, cent, u, uw, band):
    units = pg.units(line, u, uw, band)
    if not units:
        return None, NEG
    n, m = len(tr), len(units)

    def sim(b, lab):
        c = cent.get((chain, lab))
        return 0.05 if c is None else float(pg.feat(b) @ c) - 0.55
    S = np.full((n + 1, m + 1), NEG); S[0, 0] = 0
    back = {}
    for i in range(n + 1):
        for j in range(m + 1):
            if S[i, j] <= NEG / 2:
                continue
            cur = S[i, j]

            def go(i2, j2, sc, how):
                if i2 <= n and j2 <= m and cur + sc > S[i2, j2]:
                    S[i2, j2] = cur + sc; back[(i2, j2)] = (i, j, how)
            if j < m:
                U = units[j]
                go(i, j + 1, GAP_SPECK if (U["area"] < 0.15 * u * uw or U["dotsonly"]) and not U["stem"] else GAP_U, ("skipU",))
            if i < n:
                go(i + 1, j, GAP_T, ("skipT",))
            if i < n and j < m:
                t, U = tr[i], units[j]
                if t == "|":
                    if U["kind"] == "divider":
                        go(i + 1, j + 1, 0.4, ("div", U["box"]))
                    elif U["stem"] or U["dotsonly"]:
                        go(i + 1, j + 1, 0.2, ("div", U["box"]))
                else:
                    if U["kind"] == "sign" and not U["dotsonly"]:
                        go(i + 1, j + 1, sim(U["box"], t), ("one", U["box"]))
                    # merge two adjacent units into one sign
                    if j + 1 < m and units[j + 1]["kind"] == "sign":
                        A, Bu = U["box"], units[j + 1]["box"]
                        if A[0] - Bu[2] < 0.6 * uw and max(A[2], Bu[2]) - min(A[0], Bu[0]) < 2.2 * uw:
                            mb = [min(A[0], Bu[0]), min(A[1], Bu[1]), max(A[2], Bu[2]), max(A[3], Bu[3])]
                            go(i + 1, j + 2, sim(mb, t) - 0.1, ("merge", mb))
                    # split one wide unit into two signs
                    if i + 1 < n and tr[i + 1] != "|" and U["kind"] == "sign" and U["box"][2] - U["box"][0] >= 1.3 * uw:
                        sp = pg.split(U["box"])
                        if sp:
                            go(i + 2, j + 1, sim(sp[0], t) + sim(sp[1], tr[i + 1]) - 0.15, ("split", sp))
    i, j, items = n, m, []
    if S[n, m] <= NEG / 2:
        return None, NEG
    while (i, j) != (0, 0):
        pi, pj, how = back[(i, j)]
        if how[0] == "div":
            items.append(dict(kind="divider", box=how[1]))
        elif how[0] in ("one", "merge"):
            items.append(dict(kind="sign", box=how[1], **({"joined": ["reseg-merge"]} if how[0] == "merge" else {})))
        elif how[0] == "split":
            items.append(dict(kind="sign", box=how[1][1], merged=True)); items.append(dict(kind="sign", box=how[1][0], merged=True))
        elif how[0] == "skipU":
            U = units[pj]
            if U["kind"] == "divider" or U["stem"]:
                items.append(dict(kind="divider", box=U["box"]))
            elif not U["dotsonly"] and U["area"] >= 0.15 * u * uw:   # a real sign the transcription lacks: kept, unlettered
                items.append(dict(kind="sign", box=U["box"]))
        i, j = pi, pj
    items.reverse()
    return items, float(S[n, m])


def score_items(pg, items, tr, chain, cent):
    """The segmenter's own boxes under the same scoring (1:1, skips), for the keep-or-not decision."""
    seg = [it for it in items]
    n, m = len(tr), len(seg)
    S = np.full((n + 1, m + 1), NEG); S[0, :] = GAP_U * np.arange(m + 1); S[:, 0] = GAP_T * np.arange(n + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            t, it = tr[i - 1], seg[j - 1]
            if (t == "|") != (it["kind"] == "divider"):
                pr = NEG
            elif t == "|":
                pr = 0.4
            else:
                c = cent.get((chain, t))
                pr = 0.05 if c is None else float(pg.feat(it["box"]) @ c) - 0.55
            S[i, j] = max(S[i - 1, j - 1] + pr, S[i - 1, j] + GAP_T, S[i, j - 1] + GAP_U)
    return float(S[n, m])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--pages")
    ap.add_argument("--accepted", type=Path, default=CORPUS / "reseg_accepted.json",
                    help="lines allowed to take the new boxes (reviewed); 'all' to accept every line that scores better")
    a = ap.parse_args()
    SEG.MASTER = str(a.images / "master")
    out = a.out or a.images / "signs_v3"
    ids, cpages = page_ids(), chain_pages()
    signs = json.loads((BOOK / "signs.json").read_text(encoding="utf-8"))
    # the transcribed lines, placed as decipher.json placed them (its offsets included)
    dec = json.loads((BOOK / "decipher.json").read_text(encoding="utf-8"))["pages"]
    want = {}
    for f in sorted((CORPUS / "keys_eye").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        cl, chain = d.get("cipher_lines"), d.get("chain_id") or f.stem
        if not isinstance(cl, dict):
            continue
        folios, fi, last = cpages.get(chain) or [chain.split(".")[0]], 0, 0
        for key, seq in cl.items():
            m = re.match(r"^(\d+[rv])(?:_l|\.|)(\d+)$", key)
            if m:
                folio, line = m.group(1), int(m.group(2))
            elif re.match(r"^\d+$", key):
                line = int(key)
                if line < last and fi + 1 < len(folios):
                    fi += 1
                folio = folios[fi]
            else:
                continue
            last = line
            image = ids.get(folio)
            if not image:
                continue
            named = dec.get(image, {}).get("chainLines", {}).get(chain, [])
            # decipher.json may have shifted this chain's lines on this page: follow the same offset
            off = 0
            mine = sorted(int(k) for k in named)
            if mine and line not in mine:
                cands = [o for o in (-2, -1, 1, 2) if line + o in mine]
                off = cands[0] if cands else 0
            want.setdefault(image, []).append(dict(chain=chain, line=line + off, tr=tokens(seq)))
    only = {int(x) for x in a.pages.split(",")} if a.pages else None
    pages = {}
    allpages = sorted({f"0084_{d.name}" for d in (a.images / "signs_v2").iterdir() if (d / "lines.json").exists()})
    for image in allpages:
        n = int(image[-4:])
        if only and n not in only:
            continue
        pages[image] = Page(n, a.images)
    # centroids from the segmenter's lines whose sign count already matches, with master crops
    acc = {}
    for image, recs in want.items():
        if image not in pages:
            continue
        pg = pages[image]
        byidx = {l["index"]: l for l in pg.lines["lines"]}
        for rec in recs:
            L = byidx.get(rec["line"])
            if not L or "items" not in L:
                continue
            sg = [it for it in L["items"] if it["kind"] == "sign"]
            labs = [t for t in rec["tr"] if t != "|"]
            if len(sg) == len(labs):
                for it, lab in zip(sg, labs):
                    acc.setdefault((rec["chain"], lab), []).append(pg.feat(it["box"]))
    cent = {k: np.mean(v, 0) for k, v in acc.items()}
    accepted = None
    if str(a.accepted) != "all" and Path(a.accepted).exists():
        accepted = set(json.loads(Path(a.accepted).read_text(encoding="utf-8"))["accepted"])
    stats = dict(lines=0, changed=0, not_accepted=0, count_match_before=0, count_match_after=0, red_dropped=0, red_trimmed=0)
    for image, pg in pages.items():
        byidx = {l["index"]: l for l in pg.lines["lines"]}
        for rec in want.get(image, []):
            L = byidx.get(rec["line"])
            if not L or "items" not in L:
                continue
            sg = [it for it in L["items"] if it["kind"] == "sign"]
            if not sg:
                continue
            stats["lines"] += 1
            u = float(np.median([b["box"][3] - b["box"][1] for b in sg]))
            uw = float(np.median([b["box"][2] - b["box"][0] for b in sg]))
            band = (float(np.median([b["box"][1] for b in sg])) - 0.45 * u, float(np.median([b["box"][3] for b in sg])) + 0.45 * u)
            labs = [t for t in rec["tr"] if t != "|"]
            stats["count_match_before"] += len(sg) == len(labs)
            new, sc = segment_line(pg, L, rec["tr"], rec["chain"], cent, u, uw, band)
            old = score_items(pg, L["items"], rec["tr"], rec["chain"], cent)
            nn = sum(1 for it in new or [] if it["kind"] == "sign")
            closer = abs(nn - len(labs)) < abs(len(sg) - len(labs))
            level = abs(nn - len(labs)) == abs(len(sg) - len(labs))
            # never accept a line that loses signs the transcription needs, or dividers it had
            lost_div = sum(1 for it in L["items"] if it["kind"] == "divider") - sum(1 for it in new or [] if it["kind"] == "divider")
            ok = new and sc > old + 0.2 and (closer or (level and sc > old + 0.6)) and lost_div <= 1
            if ok and accepted is not None and f"{image}:{L['index']}" not in accepted:
                stats["not_accepted"] += 1; ok = False
            if ok:
                L["reseg"] = {"from": len(sg), "score_gain": round(sc - old, 2), "chain": rec["chain"]}
                L["items"] = new
                L["n_signs"] = sum(1 for it in new if it["kind"] == "sign")
                L["n_dividers"] = sum(1 for it in new if it["kind"] == "divider")
                stats["changed"] += 1
            stats["count_match_after"] += sum(1 for it in L["items"] if it["kind"] == "sign") == len(labs)
        # every cipher line, re-segmented or not: drop items that are mostly reddish ink (red glosses, hole edges)
        # and shrink the others to their black ink
        for L in pg.lines["lines"]:
            if "items" not in L:
                continue
            keep = []
            for it in L["items"]:
                if pg.red_share(it["box"]) > 0.5:
                    stats["red_dropped"] += 1
                    continue
                if pg.red_share(it["box"]) > 0:
                    nb = pg.tight(it["box"], black_only=True)
                    if nb != [int(v) for v in it["box"]]:
                        stats["red_trimmed"] += 1
                        it["box"] = nb
                keep.append(it)
            if len(keep) != len(L["items"]):
                L["items"] = keep
                L["n_signs"] = sum(1 for it in keep if it["kind"] == "sign")
                L["n_dividers"] = sum(1 for it in keep if it["kind"] == "divider")
        # write the page: lines.json, index.json and every crop re-cut from the master
        d = out / f"{pg.n:04d}"; d.mkdir(parents=True, exist_ok=True)
        index = []
        for L in pg.lines["lines"]:
            if "items" not in L:
                continue
            k = 0
            for it in L["items"]:
                if it["kind"] == "divider":
                    name = "%02d_%dd.png" % (L["index"], k)
                else:
                    k += 1
                    name = "%02d_%d.png" % (L["index"], k)
                cv2.imwrite(str(d / name), SEG.norm_crop(pg.g, [int(v) for v in it["box"]]))
                index.append(dict(file=name, image=pg.n, line=L["index"], pos=k, kind=it["kind"], box=[int(v) for v in it["box"]],
                                  red=it.get("red", []), merged=bool(it.get("merged")), joined=it.get("joined", []), how=it.get("how")))
        (d / "index.json").write_text(json.dumps(index), encoding="utf-8")
        (d / "lines.json").write_text(json.dumps(pg.lines, default=int), encoding="utf-8")
        print(image, "done", flush=True)
    print(json.dumps(stats))


if __name__ == "__main__":
    main()

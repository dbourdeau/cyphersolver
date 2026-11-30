"""Sign-level data for the LJS 51 viewer: decipher-on-the-page, glyph similarity and alphabet families.

    python tools/build_ljs51_viewer_analysis.py --images output/ljs51

Reads docs/ljs51-book/signs.json (from build_ljs51_viewer_data.py, whose row and sign order it keeps),
output/ljs51/signs_v2/<n>/ (the segmenter's lines.json and 64-px sign crops), and
targets/ljs51corpus/keys_eye/<chain>.json (each chain's cipher lines as sign labels and its sign-to-letter
alignment). Writes, in docs/ljs51-book/:

  decipher.json  {"pages": {image: {"lines": {line index: [[chain, label, letter, how] | null per sign box]},
                                     "chainLines": {chain: [line indices]}}},
                  "glyph": {chain: {label: [image, row, k]}}, "stats": {...}}
                 how = "exact" (the line's sign count matches the transcription and the glyphs agree), "aligned"
                 (matched by an alignment of signs and word dividers that scores each box against the average
                 glyph of each label in that chain, taken from the exact lines; counts differ by at most 4) or
                 "doubtful" (aligned, but the glyphs fit their labels poorly: mean similarity under 0.5).
                 chainLines are the lines each chain's transcription names: the viewer boxes these instead of the
                 segmenter's own cipher/naskh call. Where the transcribers' line numbers run one or two off the
                 segmenter's on a page, the offset that best matches the per-line sign counts is applied (stats:
                 offset_fixed). Lines it cannot place (margins, split lines) are left out; a line where the
                 transcription has at most 5 signs and the segmenter cut none (a cipher fragment in a naskh line)
                 is listed under "fragments" and not boxed.
  glyphs/<image>.jpg   the page's sign crops as a sprite, 32 px a tile, 16 tiles a row, in signs.json order.
  glyphs/<image>.json  {"n": [[[image number, row, k, similarity %], ...8] per sign]}: the nearest signs anywhere in the
                       book (HOG features of the 64-px crops, PCA to 64 dimensions, cosine similarity).
  families.json  {"chains": {chain: {"family": id, "similar": [[chain, score], ...6]}},
                  "families": {id: [chains]}}: each chain's alphabet as a histogram over 400 glyph clusters
                 (k-means on the same features), compared by cosine similarity of tf-idf histograms; families are
                 average-linkage clusters at cosine distance 0.6. Similar shapes, not proof of a shared key.

targets/ljs51corpus/viewer_overrides.json: "lines" ({image: {line index: "cipher" | "arabic"}}) corrects the
segmenter's call for a line (applied to signs.json here, starting from the segmenter's raw call each run);
"chain_lines" ({image: {chain: [line indices]}}) adds cipher lines a chain's transcription does not name to its
box (decipher.json chainLines; no letters).
"""
import os
import argparse, json, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SIGNS_DIR = "signs_v2"   # --signs: the segmentation export to read (signs_v3 = re-segmented, tools/ljs51_resegment.py)
BOOK = ROOT / "docs" / "ljs51-book"
CORPUS = ROOT / "targets" / "ljs51corpus"
TILE, PER_ROW, K = 32, 16, 8


def page_ids():
    return {p["label"].replace("fol. ", ""): p["id"] for p in json.loads((BOOK / "pages.json").read_text(encoding="utf-8"))}


def chain_pages():
    out = {}
    for c in json.loads((CORPUS / "chains_all.json").read_text(encoding="utf-8")):
        out[c["chain_id"]] = [str(p.get("folio")) for p in c.get("pages", [])]
    return out


def tokens(seq):
    if isinstance(seq, list):
        seq = " ".join(seq)
    return [t for t in str(seq).replace("|", " | ").split() if t]


def align(trans, seg):
    """Edit-distance alignment of transcription tokens ('|' or a label) with segmenter items ('s' or 'd').
    Returns {segmenter sign index: transcription sign index}."""
    a = ["d" if t == "|" else "s" for t in trans]
    n, m = len(a), len(seg)
    D = np.zeros((n + 1, m + 1)); D[:, 0] = np.arange(n + 1); D[0, :] = np.arange(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            sub = 0 if a[i - 1] == seg[j - 1] else 2.5
            D[i, j] = min(D[i - 1, j - 1] + sub, D[i - 1, j] + 1, D[i, j - 1] + 1)
    i, j, pairs = n, m, []
    while i and j:
        sub = 0 if a[i - 1] == seg[j - 1] else 2.5
        if D[i, j] == D[i - 1, j - 1] + sub:
            pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif D[i, j] == D[i - 1, j] + 1:
            i -= 1
        else:
            j -= 1
    ti = [k for k, t in enumerate(a) if t == "s"]; si = [k for k, t in enumerate(seg) if t == "s"]
    tpos = {k: n_ for n_, k in enumerate(ti)}; spos = {k: n_ for n_, k in enumerate(si)}
    return {spos[j]: tpos[i] for i, j in pairs if a[i] == "s" and seg[j] == "s"}


_seg_cache = {}


def seg_lines(images, image):
    """The segmenter's lines for a page, by line index (raw: its own cipher/naskh call)."""
    if image not in _seg_cache:
        lj = json.loads((images / SIGNS_DIR / image[-4:] / "lines.json").read_text(encoding="utf-8"))["lines"]
        _seg_cache[image] = {x["index"]: x for x in lj}
    return _seg_cache[image]


class Glyphs:
    """HOG features of the segmenter's 64-px sign crops, by (image, line index, k), k counted from the right."""
    def __init__(self, images):
        self.images, self.idx, self.cache = images, {}, {}

    def __call__(self, image, line, k):
        from PIL import Image
        from skimage.feature import hog
        key = (image, line, k)
        if key not in self.cache:
            if image not in self.idx:
                recs = json.loads((self.images / SIGNS_DIR / image[-4:] / "index.json").read_text(encoding="utf-8"))
                self.idx[image] = {(r["line"], r["pos"]): r["file"] for r in recs if r["kind"] == "sign"}
            fn = self.idx[image].get((line, k + 1))
            v = None
            if fn:
                a = 1 - np.asarray(Image.open(self.images / SIGNS_DIR / image[-4:] / fn).convert("L").resize((64, 64)), float) / 255
                v = hog(a, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2))
                v = v / (np.linalg.norm(v) + 1e-9)
            self.cache[key] = v
        return self.cache[key]


def glyph_align(trans, seg, feats, cent, chain):
    """Align transcription tokens (labels and '|') with the segmenter's items ('s' with a feature, or 'd'),
    scoring a sign pair by how much the box looks like that label's average glyph in this chain.
    Returns ({segmenter sign index: transcription sign index}, total score)."""
    n, m = len(trans), len(seg)
    GAP, NEG = -0.3, -1e9

    def pair(i, j):
        t, s_ = trans[i], seg[j]
        if (t == "|") != (s_ == "d"):
            return NEG
        if t == "|":
            return 0.4
        c, f = cent.get((chain, t)), feats[j]
        return float(f @ c) - 0.55 if c is not None and f is not None else 0.05
    S = np.full((n + 1, m + 1), NEG); S[0, :] = GAP * np.arange(m + 1); S[:, 0] = GAP * np.arange(n + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            S[i, j] = max(S[i - 1, j - 1] + pair(i - 1, j - 1), S[i - 1, j] + GAP, S[i, j - 1] + GAP)
    i, j, pairs = n, m, []
    while i and j:
        if S[i, j] == S[i - 1, j - 1] + pair(i - 1, j - 1):
            pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif S[i, j] == S[i - 1, j] + GAP:
            i -= 1
        else:
            j -= 1
    ti = {k: n_ for n_, k in enumerate(k for k, t in enumerate(trans) if t != "|")}
    si = {k: n_ for n_, k in enumerate(k for k, t in enumerate(seg) if t != "d")}
    return {si[j]: ti[i] for i, j in pairs if trans[i] != "|" and seg[j] != "d"}, float(S[n, m])


TRANS_DUMP = {}

def build_decipher(images, signs):
    ids, cpages = page_ids(), chain_pages()
    glyphs = Glyphs(images)
    pages, glyph, records, raw = {}, {}, [], []
    st = {"lines": 0, "exact": 0, "aligned": 0, "exact_realigned": 0, "doubtful_lines": 0, "skipped_far": 0,
          "unplaced": 0, "offset_fixed": 0, "offset_lines": 0, "fragment_lines": 0, "signs_lettered": 0}
    # pass 1: place every transcribed line on its page
    for f in sorted((CORPUS / "keys_eye").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        cl, chain = d.get("cipher_lines"), d.get("chain_id") or f.stem
        al = d.get("alignment") or []
        if isinstance(cl, int) and al and all(isinstance(r, list) and len(r) >= 4 and isinstance(r[0], int) and isinstance(r[1], int) for r in al):
            # the record gives only the number of cipher lines, but its alignment numbers every sign by line and position
            # (63v.1: [line, position, label, letter, word]): the sign sequence of each line is rebuilt from it, on the
            # chain's own folio, line n = manuscript line n
            folio = re.match(r"\d+[rv]", chain).group(0)
            seqs = {}
            for r in sorted(al, key=lambda r: (r[0], r[1])):
                seqs.setdefault(r[0], []).append(r[2])
            cl = {f"{folio}_l{n:02d}": " ".join(labs) for n, labs in sorted(seqs.items())}
            al = [[f"{folio}_l{r[0]:02d}", r[1], r[2], r[3]] for r in al]
        if not isinstance(cl, dict):
            continue
        letters = {}
        for row in al:
            if isinstance(row, list) and len(row) >= 4 and isinstance(row[1], int) and isinstance(row[3], str):
                letters[(str(row[0]), row[1])] = row[3]
        # a chain transcribed left to right within each line (105v.6) is aligned mirrored; a chain whose own record
        # finds its key inconsistent (consistency of letter per shape under 0.6: 22v.9, 0.40) gets doubtful letters
        ltr = "left-to-right" in str(d.get("direction", ""))
        meas = d.get("measures") if isinstance(d.get("measures"), dict) else {}
        weak = isinstance(meas.get("consistency_letter"), (int, float)) and meas["consistency_letter"] < 0.6
        folios, fi, last = cpages.get(chain) or [chain.split(".")[0]], 0, 0
        for key, seq in cl.items():
            m = re.match(r"^(\d+[rv])(?:_l|\.|)(\d+)$", key)
            if m:
                folio, line = m.group(1), int(m.group(2))
            elif re.match(r"^\d+$", key):            # a bare line number: the chain's pages in order
                line = int(key)
                if line < last and fi + 1 < len(folios):
                    fi += 1
                folio = folios[fi]
            else:
                st["unplaced"] += 1; continue
            last = line
            image = ids.get(folio)
            if not image or image not in signs:
                st["unplaced"] += 1; continue
            raw.append(dict(chain=chain, key=key, image=image, line=line, tr=tokens(seq), letters=letters, ltr=ltr, weak=weak))
    # The transcribers numbered lines by eye; the segmenter counts every text line it finds. On some pages the two
    # differ by a line or two (a heading or a faint line counted on one side only). For each chain on each page,
    # try offsets of -2..+2 and keep the one whose segmenter lines best match the transcribed sign counts and are
    # cipher lines by the segmenter's own call.
    groups = {}
    for rec in raw:
        groups.setdefault((rec["chain"], rec["image"]), []).append(rec)
    for (chain, image), recs in groups.items():
        segl = seg_lines(images, image)

        def fit(o):
            sc = 0.0
            for rec in recs:
                x = segl.get(rec["line"] + o)
                if not x:
                    sc -= 1.5; continue
                ns = sum(t != "|" for t in rec["tr"]); nb = sum(1 for it in x.get("items", []) if it["kind"] == "sign")
                sc += (1.0 if x["kind"] == "cipher" else -0.5) - min(1.5, abs(ns - nb) / max(ns, 1) * 3)
            return sc - 0.15 * abs(o)
        best = max(range(-2, 3), key=fit)
        if best and fit(best) > fit(0) + 0.5:
            st["offset_fixed"] += 1
            st["offset_lines"] += len(recs)
            for rec in recs:
                rec["line"] += best
        rows = signs[image]
        for rec in recs:
            r = next((k for k, row in enumerate(rows) if row[0] == rec["line"]), None)
            if r is None:
                st["unplaced"] += 1; continue
            seg = ["s" if it["kind"] == "sign" else "d" for it in segl[rec["line"]].get("items", [])]
            st["lines"] += 1
            page = pages.setdefault(image, {"lines": {}, "chainLines": {}})
            if not seg.count("s") and sum(t != "|" for t in rec["tr"]) <= 5:
                # a few cipher signs inside a naskh line that the segmenter did not cut: boxing the whole line would
                # take in the naskh, so the line is recorded but not boxed
                page.setdefault("fragments", {}).setdefault(chain, []).append(rec["line"])
                st["fragment_lines"] += 1
                continue
            page["chainLines"].setdefault(chain, []).append(rec["line"])   # boxed even when its letters cannot be placed
            records.append(dict(rec, r=r, seg=seg))
    # glyph centroids per (chain, label), from the lines whose sign count matches the transcription
    acc = {}
    for rec in records:
        labels = [t for t in rec["tr"] if t != "|"]
        if rec.get("ltr"):
            labels = labels[::-1]
        if len(labels) == rec["seg"].count("s"):
            for k, lab in enumerate(labels):
                v = glyphs(rec["image"], rec["line"], k)
                if v is not None:
                    acc.setdefault((rec["chain"], lab), []).append(v)
    cent = {k: np.mean(v, 0) for k, v in acc.items()}

    def sim(image, line, sk, chain, lab):
        v, c = glyphs(image, line, sk), cent.get((chain, lab))
        return None if v is None or c is None else float(v @ c)
    # pass 2: map signs to labels; uneven lines (and even ones whose glyphs disagree) by glyph-scored alignment
    for rec in records:
        tr, seg, chain, image, line = rec["tr"], rec["seg"], rec["chain"], rec["image"], rec["line"]
        if rec.get("ltr"):
            tr = tr[::-1]                     # the segmenter reads right to left
        labels = [t for t in tr if t != "|"]
        ns, nb = len(labels), seg.count("s")
        if abs(ns - nb) > 4:
            st["skipped_far"] += 1; continue
        feats, k = [], 0
        for it in seg:
            if it == "s":
                feats.append(glyphs(image, line, k)); k += 1
            else:
                feats.append(None)
        mapping, score = glyph_align(tr, seg, feats, cent, chain)
        how = "aligned"
        if ns == nb:
            ident = {i: i for i in range(nb)}
            # the identity's score under the same scoring (dividers counted alike), kept unless clearly beaten
            sid = sum((x - 0.55) if x is not None else 0.05 for x in (sim(image, line, i, chain, labels[i]) for i in range(nb)))
            sid += 0.4 * min(sum(t == "|" for t in tr), seg.count("d"))
            if mapping == ident or score <= sid + 0.6:
                mapping, how = ident, "exact"
            else:
                st["exact_realigned"] += 1
        st[how] += 1
        sims = [x for x in (sim(image, line, sk, chain, labels[tk]) for sk, tk in mapping.items()) if x is not None]
        doubtful = how == "aligned" and len(sims) >= 4 and float(np.mean(sims)) < 0.5
        st["doubtful_lines"] += doubtful
        out = pages[image]["lines"].setdefault(str(line), [None] * nb)
        for sk, tk in mapping.items():
            lab = labels[tk]
            pos = ns - tk if rec.get("ltr") else tk + 1          # position in the transcription's own order
            let = rec["letters"].get((rec["key"], pos))
            out[sk] = [chain, lab, let, "doubtful" if doubtful or rec.get("weak") else how]
            st["signs_lettered"] += let is not None
            glyph.setdefault(chain, {}).setdefault(lab, [image, rec["r"], sk])
        if os.environ.get("LJS51_TRANS_DUMP"):          # the transcription behind each lettered line, for relabel checks
            TRANS_DUMP[f"{image}|{line}"] = {"chain": chain, "labels": labels, "how": how, "map": {str(sk): tk for sk, tk in mapping.items()},
                                             "letters": [rec["letters"].get((rec["key"], ns - tk if rec.get("ltr") else tk + 1)) for tk in range(ns)]}
    # the tree script on f. 63v (chain 63v.trees): tools/ljs51_tree_segment.py cut one box per tree on lines 8-12;
    # in reading order tree n carries letter n of the compiler's plaintext (keys/f63v_trees.json, 79 trees)
    tf = CORPUS / "keys" / "f63v_trees.json"
    tlines = {x["index"]: x for x in seg_lines(images, "0084_0131").values()} if (images / SIGNS_DIR / "0131").exists() else {}
    if tf.exists() and all(tlines.get(i, {}).get("trees") for i in range(8, 13)):
        plain = json.loads(tf.read_text(encoding="utf-8"))["plaintext"]
        n_trees = sum(len(tlines[i]["items"]) for i in range(8, 13))
        # the red gloss over each tree and its branch counts, read by eye (tree_glosses.json): a tree is filed under
        # its gloss; when its left/right branches do not give that letter under the rule, it is marked doubtful
        gl = CORPUS / "tree_glosses.json"
        glosses = {t["n"]: t for t in json.loads(gl.read_text(encoding="utf-8"))["trees"]} if gl.exists() else {}
        if n_trees == len(plain):
            page = pages.setdefault("0084_0131", {"lines": {}, "chainLines": {}})
            j = 0
            for i in range(8, 13):
                cells = []
                for _ in tlines[i]["items"]:
                    t = glosses.get(j + 1, {})
                    letter = t.get("gloss") if t.get("gloss") not in (None, "?") else plain[j]
                    how = "exact" if not t or t.get("rule") == letter else "doubtful"
                    cells.append(["63v.trees", "tree " + letter, letter, how]); j += 1
                page["lines"][str(i)] = cells
            page["chainLines"]["63v.trees"] = list(range(8, 13))
            st["tree_signs"] = n_trees
            st["signs_lettered"] += n_trees
    # reviewed corrections from the sign catalogue (tools/ljs51_token_catalogue.py): an instance moved to the label it
    # is, with that label's key letter in its chain, or (label null) a box that is no sign of the chain: letter removed
    rl = CORPUS / "sign_relabels.json"
    if rl.exists():
        keys = {}
        for f in (CORPUS / "keys_eye").glob("*.json"):
            dd = json.loads(f.read_text(encoding="utf-8"))
            if isinstance(dd.get("key"), dict):
                kk = {}
                for lab, v in dd["key"].items():
                    if isinstance(v, dict):
                        num = {l: c for l, c in v.items() if isinstance(c, (int, float))}
                        if num:
                            kk[lab] = max(num, key=num.get)
                    elif isinstance(v, str):
                        kk[lab] = v
                keys[dd.get("chain_id") or f.stem] = kk
        st["relabelled"] = st["unlettered"] = 0
        for fix in json.loads(rl.read_text(encoding="utf-8")).get("fixes", []):
            cells = pages.get(fix["image"], {}).get("lines", {}).get(str(fix["line"]))
            if not cells or fix["k"] >= len(cells) or not cells[fix["k"]] or cells[fix["k"]][0] != fix["chain"]:
                st.setdefault("relabel_missed", 0); st["relabel_missed"] += 1; continue
            if fix.get("to"):
                # 'letter': the shape is 'to', but the compiler's plaintext needs another letter here (a slip or variant)
                cells[fix["k"]] = ([fix["chain"], fix["to"], fix["letter"], "clear" if fix["to"] == "clear" else "off-key"] if fix.get("letter") else
                                   [fix["chain"], fix["to"], keys.get(fix["chain"], {}).get(fix["to"]), "relabelled"])
                st["relabelled"] += 1
            else:
                cells[fix["k"]] = None
                st["unlettered"] += 1
        # 'adds': a box the alignment left unlettered (or a fix dropped) that is the sign the plaintext needs there, found
        # by eye in the review of dropped boxes (typically the neighbour of a dropped box when a run is shifted by one)
        st["added"] = 0
        for ad in json.loads(rl.read_text(encoding="utf-8")).get("adds", []):
            cells = pages.get(ad["image"], {}).get("lines", {}).get(str(ad["line"]))
            if not cells or ad["k"] >= len(cells) or cells[ad["k"]]:      # only an empty box
                st.setdefault("add_missed", 0); st["add_missed"] += 1; continue
            cells[ad["k"]] = [ad["chain"], ad["to"], ad.get("letter") or keys.get(ad["chain"], {}).get(ad["to"]), "relabelled"]
            st["added"] += 1
        merges = {(m["chain"], m["frm"]): m["to"] for m in json.loads(rl.read_text(encoding="utf-8")).get("merges", [])}
        st["merged_labels"] = 0
        for pg in pages.values():
            for cells in pg["lines"].values():
                for i, c in enumerate(cells):
                    if c and (c[0], c[1]) in merges:
                        to = merges[(c[0], c[1])]
                        cells[i] = [c[0], to, keys.get(c[0], {}).get(to, c[2]), c[3]]
                        st["merged_labels"] += 1
    if os.environ.get("LJS51_TRANS_DUMP"):
        Path(os.environ["LJS51_TRANS_DUMP"]).write_text(json.dumps(TRANS_DUMP, ensure_ascii=False), encoding="utf-8")
    (BOOK / "decipher.json").write_text(json.dumps({"pages": pages, "glyph": glyph, "stats": st}, ensure_ascii=False,
                                                   separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print("decipher.json:", st)
    return pages


def write_decipher(pages):
    path = BOOK / "decipher.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    d["pages"] = pages
    path.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


def apply_overrides(signs, pages, images):
    ov = CORPUS / "viewer_overrides.json"
    conf = json.loads(ov.read_text(encoding="utf-8")) if ov.exists() else {}
    fixes = conf.get("lines", {})
    # cipher lines of a chain that its transcription does not name (seen on the box-review sheets): boxed, no letters
    for image, per in conf.get("chain_lines", {}).items():
        page = pages.setdefault(image, {"lines": {}, "chainLines": {}})
        for chain, lines in per.items():
            page["chainLines"].setdefault(chain, [])
            page["chainLines"][chain] = sorted(set(page["chainLines"][chain]) | set(lines))
    n = 0
    for image, rows in signs.items():
        named = {l for ls in (pages.get(image, {}).get("chainLines") or {}).values() for l in ls}
        segl = seg_lines(images, image)
        heights = sorted(r[2][3] - r[2][1] for r in rows)
        median = heights[len(heights) // 2] if heights else 0
        for row in rows:
            row[1] = segl[row[0]]["kind"] if row[0] in segl else row[1]   # the segmenter's own call, then corrections
            if median and row[2][3] - row[2][1] > 2.5 * median:
                # a line box many lines tall is a segmenter fault (three on the whole manuscript): the box shrinks
                # to its signs, or the line is marked void and never feeds a viewer box
                if row[3]:
                    row[2] = [min(b[0] for b in row[3]), min(b[1] for b in row[3]), max(b[2] for b in row[3]), max(b[3] for b in row[3])]
                else:
                    row[1] = "void"; n += 1; continue
            want = fixes.get(image, {}).get(str(row[0])) or ("cipher" if row[0] in named else None)
            if want and row[1] != want:
                row[1] = want; n += 1
    (BOOK / "signs.json").write_text(json.dumps(signs, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print("signs.json: line kinds corrected:", n)


def build_glyphs(images, signs, pages):
    from PIL import Image
    from skimage.feature import hog
    from sklearn.decomposition import PCA
    from sklearn.cluster import MiniBatchKMeans
    from sklearn.neighbors import NearestNeighbors
    dest = BOOK / "glyphs"; dest.mkdir(exist_ok=True)
    refs, feats = [], []
    for image in sorted(signs):
        idx = json.loads((images / SIGNS_DIR / image[-4:] / "index.json").read_text(encoding="utf-8"))
        files = {}
        for rec in idx:
            if rec["kind"] == "sign":
                files[(rec["line"], rec["pos"])] = rec["file"]
        tiles = []
        for r, row in enumerate(signs[image]):
            for k in range(len(row[3])):
                fn = files.get((row[0], k + 1))
                im = Image.open(images / SIGNS_DIR / image[-4:] / fn).convert("L") if fn else Image.new("L", (64, 64), 255)
                im = im.resize((64, 64))
                a = 1 - np.asarray(im, float) / 255
                feats.append(hog(a, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2)))
                refs.append((image, r, k)); tiles.append(im.resize((TILE, TILE), Image.LANCZOS))
        if tiles:
            rows_n = (len(tiles) + PER_ROW - 1) // PER_ROW
            sheet = Image.new("L", (TILE * PER_ROW, TILE * rows_n), 255)
            for i, t in enumerate(tiles):
                sheet.paste(t, ((i % PER_ROW) * TILE, (i // PER_ROW) * TILE))
            sheet.save(dest / f"{image}.jpg", quality=72, optimize=True)
    X = np.array(feats, dtype=np.float32)
    Z = PCA(64, random_state=0).fit_transform(X)
    Z /= np.linalg.norm(Z, axis=1, keepdims=True) + 1e-9
    nn = NearestNeighbors(n_neighbors=K + 1, metric="cosine").fit(Z)
    dist, ind = nn.kneighbors(Z)
    per = {}
    for i, (image, r, k) in enumerate(refs):
        out = [[int(refs[j][0][-4:]), refs[j][1], refs[j][2], round(100 * (1 - float(dd)))] for j, dd in zip(ind[i], dist[i]) if j != i][:K]
        per.setdefault(image, []).append(out)
    for image, lst in per.items():
        (dest / f"{image}.json").write_text(json.dumps({"n": lst}, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print("glyphs:", len(refs), "signs on", len(per), "pages")
    # alphabet families
    km = MiniBatchKMeans(400, random_state=0, n_init=3, batch_size=2048).fit(Z)
    lab = dict(zip(refs, km.labels_))
    hist = {}
    for image, page in pages.items():
        rows = signs[image]
        for line, cells in page["lines"].items():
            r = next(k for k, row in enumerate(rows) if row[0] == int(line))
            for k, cell in enumerate(cells):
                if cell:
                    hist.setdefault(cell[0], np.zeros(400))[lab[(image, r, k)]] += 1
    chains = sorted(c for c, h in hist.items() if h.sum() >= 8)
    H = np.array([hist[c] for c in chains])
    idf = np.log(len(chains) / (1 + (H > 0).sum(0)))
    H = H * idf; H /= np.linalg.norm(H, axis=1, keepdims=True) + 1e-9
    S = H @ H.T
    from scipy.cluster.hierarchy import linkage, fcluster
    from scipy.spatial.distance import squareform
    Dm = np.clip(1 - S, 0, 2); np.fill_diagonal(Dm, 0)
    fam = fcluster(linkage(squareform(Dm, checks=False), "average"), 0.6, "distance")
    out = {"chains": {}, "families": {}}
    for i, c in enumerate(chains):
        order = [j for j in np.argsort(-S[i]) if j != i][:6]
        out["chains"][c] = {"family": int(fam[i]), "similar": [[chains[j], round(float(S[i, j]), 3)] for j in order]}
        out["families"].setdefault(str(int(fam[i])), []).append(c)
    out["families"] = {k: v for k, v in out["families"].items()}
    (BOOK / "families.json").write_text(json.dumps(out, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    sizes = sorted((len(v) for v in out["families"].values()), reverse=True)
    print("families.json:", len(chains), "chains,", len(sizes), "families, largest", sizes[:8])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--signs", default="signs_v2")
    a = ap.parse_args()
    globals()["SIGNS_DIR"] = a.signs
    signs = json.loads((BOOK / "signs.json").read_text(encoding="utf-8"))
    pages = build_decipher(a.images, signs)
    apply_overrides(signs, pages, a.images)
    write_decipher(pages)
    # every lettered line must have exactly as many labels as signs.json has boxes on it, or the viewer would draw the
    # letters on the wrong boxes (signs.json comes from build_ljs51_viewer_data.py: rerun it after any re-segmentation)
    bad = [(pid, line, len(cells)) for pid, pg in pages.items() for line, cells in pg["lines"].items()
           if len(next((r[3] for r in signs.get(pid, []) if r[0] == int(line)), [])) != len(cells)]
    if bad:
        raise SystemExit(f"signs.json and decipher.json disagree on {len(bad)} lines, e.g. {bad[:5]}: "
                         f"rerun build_ljs51_viewer_data.py --signs {SIGNS_DIR} first")
    build_glyphs(a.images, signs, pages)

"""Sign-level data for the LJS 51 viewer: decipher-on-the-page, glyph similarity and alphabet families.

    python tools/build_ljs51_viewer_analysis.py --images output/ljs51

Reads docs/ljs51-book/signs.json (from build_ljs51_viewer_data.py, whose row and sign order it keeps),
output/ljs51/signs_v2/<n>/ (the segmenter's lines.json and 64-px sign crops), and
targets/ljs51corpus/keys_eye/<chain>.json (each chain's cipher lines as sign labels and its sign-to-letter
alignment). Writes, in docs/ljs51-book/:

  decipher.json  {"pages": {image: {"lines": {line index: [[chain, label, letter, how] | null per sign box]},
                                     "chainLines": {chain: [line indices]}}},
                  "glyph": {chain: {label: [image, row, k]}}, "stats": {...}}
                 how = "exact" (the line's sign count matches the transcription) or "aligned" (matched by an
                 edit-distance alignment of signs and word dividers; counts differed by at most 4).
                 chainLines are the lines each chain's transcription names: the viewer boxes these instead of the
                 segmenter's own cipher/naskh call. Lines it cannot place (margins, split lines) are left out.
  glyphs/<image>.jpg   the page's sign crops as a sprite, 32 px a tile, 16 tiles a row, in signs.json order.
  glyphs/<image>.json  {"n": [[[image number, row, k, similarity %], ...8] per sign]}: the nearest signs anywhere in the
                       book (HOG features of the 64-px crops, PCA to 64 dimensions, cosine similarity).
  families.json  {"chains": {chain: {"family": id, "similar": [[chain, score], ...6]}},
                  "families": {id: [chains]}}: each chain's alphabet as a histogram over 400 glyph clusters
                 (k-means on the same features), compared by cosine similarity of tf-idf histograms; families are
                 average-linkage clusters at cosine distance 0.6. Similar shapes, not proof of a shared key.

targets/ljs51corpus/viewer_overrides.json ({"lines": {image: {line index: "cipher" | "arabic"}}}) corrects the
segmenter's call for a line; it is applied to signs.json here.
"""
import argparse, json, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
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


def build_decipher(images, signs):
    ids, cpages = page_ids(), chain_pages()
    pages, glyph = {}, {}
    st = {"lines": 0, "exact": 0, "aligned": 0, "skipped_far": 0, "unplaced": 0, "signs_lettered": 0}
    for f in sorted((CORPUS / "keys_eye").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        cl, chain = d.get("cipher_lines"), d.get("chain_id") or f.stem
        if not isinstance(cl, dict):
            continue
        letters = {}
        for row in d.get("alignment") or []:
            if isinstance(row, list) and len(row) >= 4 and isinstance(row[1], int) and isinstance(row[3], str):
                letters[(str(row[0]), row[1])] = row[3]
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
            rows = signs.get(image) or []
            r = next((k for k, row in enumerate(rows) if row[0] == line), None)
            if r is None:
                st["unplaced"] += 1; continue
            lj = json.loads((images / "signs_v2" / image[-4:] / "lines.json").read_text(encoding="utf-8"))["lines"]
            seg_line = next(x for x in lj if x["index"] == line)
            seg = ["s" if it["kind"] == "sign" else "d" for it in seg_line.get("items", [])]
            tr = tokens(seq)
            ns, nb = sum(t != "|" for t in tr), seg.count("s")
            st["lines"] += 1
            if abs(ns - nb) > 4:
                st["skipped_far"] += 1; continue
            how = "exact" if ns == nb else "aligned"
            st[how] += 1
            mapping = {k: k for k in range(nb)} if how == "exact" else align(tr, seg)
            labels = [t for t in tr if t != "|"]
            page = pages.setdefault(image, {"lines": {}, "chainLines": {}})
            page["chainLines"].setdefault(chain, []).append(line)
            out = page["lines"].setdefault(str(line), [None] * nb)
            for sk, tk in mapping.items():
                lab = labels[tk]
                let = letters.get((key, tk + 1))
                out[sk] = [chain, lab, let, how]
                st["signs_lettered"] += let is not None
                glyph.setdefault(chain, {}).setdefault(lab, [image, r, sk])
    (BOOK / "decipher.json").write_text(json.dumps({"pages": pages, "glyph": glyph, "stats": st}, ensure_ascii=False,
                                                   separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print("decipher.json:", st)
    return pages


def apply_overrides(signs, pages):
    ov = CORPUS / "viewer_overrides.json"
    fixes = json.loads(ov.read_text(encoding="utf-8")).get("lines", {}) if ov.exists() else {}
    n = 0
    for image, rows in signs.items():
        named = {l for ls in (pages.get(image, {}).get("chainLines") or {}).values() for l in ls}
        for row in rows:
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
        idx = json.loads((images / "signs_v2" / image[-4:] / "index.json").read_text(encoding="utf-8"))
        files = {}
        for rec in idx:
            if rec["kind"] == "sign":
                files[(rec["line"], rec["pos"])] = rec["file"]
        tiles = []
        for r, row in enumerate(signs[image]):
            for k in range(len(row[3])):
                fn = files.get((row[0], k + 1))
                im = Image.open(images / "signs_v2" / image[-4:] / fn).convert("L") if fn else Image.new("L", (64, 64), 255)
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
    a = ap.parse_args()
    signs = json.loads((BOOK / "signs.json").read_text(encoding="utf-8"))
    pages = build_decipher(a.images, signs)
    apply_overrides(signs, pages)
    build_glyphs(a.images, signs, pages)

"""Master list of the LJS 51 cipher-sign snippets, grouped by chain and sign label, with outliers flagged.

    python tools/ljs51_token_catalogue.py --images output/ljs51 [--signs signs_v3] [--out output/ljs51/token-catalogue]

Reads docs/ljs51-book/decipher.json and signs.json (which sign box carries which label of which chain) and the
64-px crops of <signs>/<image>/. Writes:
  targets/ljs51corpus/sign_catalogue.json  every (chain, label): letter(s), count, and each instance (image, line, k
                                           counted from the right, letter, how placed, similarity to its label);
                                           plus "flags", the instances that look wrong (below).
  <out>/chain_<id>.jpg                     one sheet per chain: a row per label, every instance's crop; flagged
                                           instances framed red (another label fits better) or orange (fits no label).
  <out>/flags_<nn>.jpg                     review sheets: each flagged instance beside five typical members of its
                                           label and of the label proposed for it.
A flag: own = cosine similarity of the instance's HOG features to its label's centroid computed without it;
best = the most similar other label of the same chain (centroids of labels with 2+ instances). "relabel?" when
best - own >= 0.04; "outlier" when own < 0.45 and no other label fits. Labels with one instance are not judged.
targets/ljs51corpus/sign_relabels.json holds the reviewed decisions; it is applied by build_ljs51_viewer_analysis.py.
"""
import argparse, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "docs" / "ljs51-book"
CORPUS = ROOT / "targets" / "ljs51corpus"


def main():
    from skimage.feature import hog
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--signs", default="signs_v3")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    out = a.out or a.images / "token-catalogue"
    out.mkdir(parents=True, exist_ok=True)
    for f in list(out.glob("chain_*.jpg")) + list(out.glob("flags_*.jpg")):
        f.unlink()
    dec = json.loads((BOOK / "decipher.json").read_text(encoding="utf-8"))["pages"]
    signs = json.loads((BOOK / "signs.json").read_text(encoding="utf-8"))
    labels = {p["id"]: p["label"].replace("fol. ", "") for p in json.loads((BOOK / "pages.json").read_text(encoding="utf-8"))}
    files, crops = {}, {}
    inst = {}
    for image, p in dec.items():
        idx = json.loads((a.images / a.signs / image[-4:] / "index.json").read_text(encoding="utf-8"))
        fm = {(r["line"], r["pos"]): r["file"] for r in idx if r["kind"] == "sign"}
        for line, cells in p["lines"].items():
            for k, c in enumerate(cells):
                if not c:
                    continue
                fn = fm.get((int(line), k + 1))
                if not fn:
                    continue
                path = a.images / a.signs / image[-4:] / fn
                im = Image.open(path).convert("L").resize((64, 64))
                v = hog(1 - np.asarray(im, float) / 255, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2))
                v = v / (np.linalg.norm(v) + 1e-9)
                key = (c[0], c[1])
                inst.setdefault(key, []).append(dict(image=image, line=int(line), k=k, letter=c[2], how=c[3], v=v, path=str(path)))
    by_chain = {}
    for (chain, lab), lst in inst.items():
        by_chain.setdefault(chain, {})[lab] = lst
    flags = []
    for chain, labs in by_chain.items():
        sums = {lab: np.sum([i["v"] for i in lst], 0) for lab, lst in labs.items()}
        cents = {lab: sums[lab] / len(lst) for lab, lst in labs.items() if len(lst) >= 2}
        for lab, lst in labs.items():
            for i in lst:
                if len(lst) < 2:
                    i["own"] = None; continue
                loo = (sums[lab] - i["v"]) / (len(lst) - 1)
                own = float(i["v"] @ loo / (np.linalg.norm(loo) + 1e-9))
                others = [(float(i["v"] @ c / (np.linalg.norm(c) + 1e-9)), l2) for l2, c in cents.items() if l2 != lab]
                best = max(others) if others else (None, None)
                i["own"] = round(own, 3)
                kind = None
                if best[0] is not None and best[0] - own >= 0.04:
                    kind = "relabel?"
                elif own < 0.45:
                    kind = "outlier"
                if kind:
                    i["flag"] = kind
                    flags.append(dict(chain=chain, label=lab, image=i["image"], line=i["line"], k=i["k"], letter=i["letter"], how=i["how"],
                                      own=round(own, 3), best_label=best[1], best=round(best[0], 3) if best[0] is not None else None,
                                      kind=kind, folio=labels.get(i["image"])))
    # chain sheets: a row per label, its instances numbered 1.. in a fixed order (page, line, sign) so a reviewer's
    # "S6 #3" names one instance; the machine flags are not drawn, so they do not steer the reader
    for labs in by_chain.values():
        for lst in labs.values():
            lst.sort(key=lambda i: (i["image"], i["line"], i["k"]))
            for n, i in enumerate(lst):
                i["n"] = n + 1
    # master list
    cat = {}
    for chain, labs in sorted(by_chain.items()):
        cat[chain] = {}
        for lab, lst in sorted(labs.items(), key=lambda kv: int(''.join(ch for ch in kv[0] if ch.isdigit()) or 0)):
            letters = {}
            for i in lst:
                letters[i["letter"]] = letters.get(i["letter"], 0) + 1
            cat[chain][lab] = dict(count=len(lst), letters=letters,
                                   instances=[dict(n=i.get("n"), image=i["image"], folio=labels.get(i["image"]), line=i["line"], k=i["k"], letter=i["letter"],
                                                   how=i["how"], own=i.get("own"), flag=i.get("flag")) for i in lst])
    (CORPUS / "sign_catalogue.json").write_text(json.dumps(dict(
        _note="Every lettered cipher-sign snippet of LJS 51 by chain and sign label (tools/ljs51_token_catalogue.py). k counts signs from the right of the line.",
        chains=cat, flags=flags), ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        font = ImageFont.truetype("arial.ttf", 13); big = ImageFont.truetype("arial.ttf", 16)
    except OSError:
        font = big = ImageFont.load_default()
    T = 52

    for chain, labs in by_chain.items():
        rows = sorted(labs.items(), key=lambda kv: int(''.join(ch for ch in kv[0] if ch.isdigit()) or 0))
        W = 120 + T * min(24, max(len(l) for _, l in rows))
        H = 30 + sum((1 + (len(l) - 1) // 24) * (T + 16) for _, l in rows)
        sh = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(sh)
        d.text((4, 6), f"chain {chain}", fill="black", font=big)
        y = 30
        for lab, lst in rows:
            lets = "/".join(sorted({str(i['letter']) for i in lst}))
            d.text((4, y + 12), f"{lab} {lets} ({len(lst)})", fill="black", font=font)
            for n, i in enumerate(lst):
                x = 120 + (n % 24) * T; yy = y + (n // 24) * (T + 16)
                d.text((x + 2, yy), str(i["n"]), fill=(90, 90, 90), font=font)
                sh.paste(Image.open(i["path"]).convert("RGB").resize((T - 6, T - 6)), (x + 2, yy + 14))
                if i["how"] in ("relabelled",):
                    d.rectangle([x, yy + 12, x + T - 3, yy + T + 9], outline=(0, 120, 220), width=2)
            y += (1 + (len(lst) - 1) // 24) * (T + 16)
        sh.save(out / f"chain_{chain.replace('+', '_')}.jpg", quality=80)
    # flag review sheets: flagged crop | 5 of its label | 5 of proposed label
    def typical(chain, lab, n=5, skip=None):
        lst = [i for i in by_chain[chain].get(lab, []) if i is not skip and not i.get("flag")]
        lst = sorted(lst, key=lambda i: -(i.get("own") or 0))[:n]
        return lst
    PER = 10
    for s in range(0, len(flags), PER):
        part = flags[s:s + PER]
        sh = Image.new("RGB", (1240, 32 + len(part) * (T * 2 + 26)), "white"); d = ImageDraw.Draw(sh)
        d.text((4, 6), "flagged instance (red) | typical of its own label | typical of the proposed label", fill="black", font=big)
        y = 32
        for n, f in enumerate(part):
            me = next(i for i in by_chain[f["chain"]][f["label"]] if i["image"] == f["image"] and i["line"] == f["line"] and i["k"] == f["k"])
            d.text((4, y), f"#{s + n + 1} {f['chain']} {f['label']} ({f['letter']}) at {f['folio']} l.{f['line']} sign {f['k'] + 1} from right · {f['kind']} own {f['own']}"
                   + (f" · best {f['best_label']} {f['best']}" if f['best_label'] else ""), fill="black", font=font)
            yy = y + 18
            sh.paste(Image.open(me["path"]).convert("RGB").resize((T * 2 - 6, T * 2 - 6)), (4, yy))
            d.rectangle([2, yy - 2, T * 2 - 1, yy + T * 2 - 5], outline=(220, 0, 0), width=3)
            x = T * 2 + 16
            d.text((x, yy - 2), f["label"], fill="black", font=font)
            for j, i in enumerate(typical(f["chain"], f["label"], skip=me)):
                sh.paste(Image.open(i["path"]).convert("RGB").resize((T + 20, T + 20)), (x + j * (T + 24), yy + 14))
            x2 = x + 5 * (T + 24) + 30
            if f["best_label"]:
                d.text((x2, yy - 2), f["best_label"], fill="black", font=font)
                for j, i in enumerate(typical(f["chain"], f["best_label"])):
                    sh.paste(Image.open(i["path"]).convert("RGB").resize((T + 20, T + 20)), (x2 + j * (T + 24), yy + 14))
            y += T * 2 + 26
        sh.save(out / f"flags_{s // PER + 1:03d}.jpg", quality=82)
    nsign = sum(len(l) for labs in by_chain.values() for l in labs.values())
    from collections import Counter
    print(f"{nsign} snippets, {sum(len(l) for l in by_chain.values())} labels in {len(by_chain)} chains;",
          dict(Counter(f['kind'] for f in flags)), f"-> {(len(flags) + PER - 1) // PER} flag sheets in {out}")


if __name__ == "__main__":
    main()

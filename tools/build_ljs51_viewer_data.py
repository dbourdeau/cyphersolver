"""Build the data files behind the LJS 51 book viewer's reader, text, search and sign tools.

    python tools/build_ljs51_viewer_data.py --images output/ljs51

Writes, in docs/library/:
  chains.json  {image id: [chain records on that page]}: chain id, the manuscript line ranges it covers on this page,
               style, sign count, plaintext (as recorded in targets/ljs51corpus/chains_all.json), whether the
               compiler answered it, the by-eye key from keys.tsv, and the link to its write-up when one exists.
  thumbs/      150-px thumbnails of every page image, for the page grid.
  signs.json   {image id: [[line index, kind, box, [sign boxes]], ...]}: the segmenter's lines and signs
               (output/ljs51/signs_v2/<n>/lines.json) mapped onto the viewer's page textures, coordinates as
               fractions of the page image (x0, y0, x1, y1), rounded to 4 places.
--images needs master/ (the OPenn master TIFFs) and signs_v2/ (segment.py --all). Without it only chains.json
is written.
"""
import argparse, json, re, csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SIGNS_DIR = "signs_v2"   # --signs: the segmentation export to read (signs_v3 = re-segmented, tools/ljs51_resegment.py)
BOOK = ROOT / "docs" / "library"
CORPUS = ROOT / "targets" / "ljs51corpus"


# ciphers written up as targets of their own, not as ljs51-cipher-<id>.html
OWN_PAGES = {"48r.8": "ljs51f48r.html", "106v.6": "qaysarani1350.html"}


# two chain records that are one cipher (targets/ljs51corpus/build_texts.py MERGE): the page of the joint cipher
JOINT = {"46v.11": "46v.11+13r.1", "13r.1": "46v.11+13r.1", "20r.8": "20r.8+47r.1", "47r.1": "20r.8+47r.1",
         "3v.12": "3v.12+49r.1", "49r.1": "3v.12+49r.1"}


def slug(chain_id):
    if chain_id in OWN_PAGES:
        return OWN_PAGES[chain_id]
    chain_id = JOINT.get(chain_id, chain_id)
    return "ljs51-cipher-" + re.sub(r"[^a-z0-9]+", "-", chain_id.lower()).strip("-") + ".html"


def keys():
    out = {}
    with open(CORPUS / "keys.tsv", encoding="utf-8") as f:
        for row in csv.reader((l for l in f if not l.startswith("#")), delimiter="\t"):
            if len(row) < 3:
                continue
            chain, sign, letters = row[0], row[1], row[2]
            state = row[3] if len(row) > 3 else ""
            out.setdefault(chain, []).append([sign, letters, state])
    return out


def build_chains():
    pages = {p["id"]: p["label"] for p in json.loads((BOOK / "pages.json").read_text(encoding="utf-8"))}
    key = keys()
    out = {}
    for c in json.loads((CORPUS / "chains_all.json").read_text(encoding="utf-8")):
        cid = c["chain_id"]
        pt = c.get("plaintext") or {}
        text = pt.get("text") if isinstance(pt, dict) else pt
        href = slug(cid)
        rec = {
            "id": cid,
            "style": c.get("style"),
            "signs": c.get("signs_total"),
            "plaintext": None if not text or str(text).strip().lower() in ("not read", "none") else text,
            "certainty": pt.get("certainty") if isinstance(pt, dict) else None,
            "answered": c.get("answered"),
            "key": key.get(cid, []),
            "href": "../" + href if (ROOT / "docs" / href).exists() else None,
        }
        for p in c.get("pages", []):
            image = p.get("image")
            if isinstance(image, int) or str(image).isdigit():
                image = f"0084_{int(image):04d}"
            if image not in pages:
                continue
            lines = p.get("lines") or [None, None]
            page = out.setdefault(image, [])
            same = next((r for r in page if r["id"] == cid), None)
            if same:   # a chain that leaves the page and comes back (7r.12 on f. 7v): one record, several ranges
                same["ranges"].append(lines)
            else:
                page.append(dict(rec, folio=p.get("folio"), ranges=[lines]))
    for v in out.values():
        v.sort(key=lambda r: (r["ranges"][0][0] or 0))
    (BOOK / "chains.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n",
                                      encoding="utf-8", newline="\n")
    print("chains.json:", len(out), "pages,", sum(len(v) for v in out.values()), "chain entries")


def build_signs(images):
    import cv2, numpy as np
    from build_ljs51_detail import register_page
    det, match = cv2.SIFT_create(nfeatures=1400), cv2.BFMatcher()
    out = {}
    for number in range(6, 218):
        name = f"0084_{number:04d}"
        lj = images / SIGNS_DIR / f"{number:04d}" / "lines.json"
        tif = images / "master" / f"{name}.tif"
        if not lj.exists() or not tif.exists():
            continue
        page = cv2.imread(str(BOOK / "pages" / f"{name}.jpg"), cv2.IMREAD_GRAYSCALE)
        try:
            T = register_page(cv2.imread(str(tif)), page, name, det, match)
        except ValueError as e:
            print("skip", e)
            continue
        h, w = page.shape

        def box(b):
            x0, y0, x1, y1 = b
            pts = np.float32([(x0, y0), (x1, y0), (x0, y1), (x1, y1)]) @ T[:, :2].T + T[:, 2]
            lo, hi = pts.min(0), pts.max(0)
            return [round(max(0, lo[0] / w), 4), round(max(0, lo[1] / h), 4),
                    round(min(1, hi[0] / w), 4), round(min(1, hi[1] / h), 4)]

        rows = []
        for ln in json.loads(lj.read_text(encoding="utf-8"))["lines"]:
            signs = [box(it["box"]) for it in ln.get("items", []) if it.get("kind") == "sign"]
            rows.append([ln["index"], ln["kind"], box((ln["x0"], ln["y0"], ln["x1"], ln["y1"])), signs])
        out[name] = rows
    (BOOK / "signs.json").write_text(json.dumps(out, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print("signs.json:", len(out), "pages")


def build_thumbs():
    from PIL import Image
    dest = BOOK / "thumbs"
    dest.mkdir(exist_ok=True)
    for p in json.loads((BOOK / "pages.json").read_text(encoding="utf-8")):
        src = BOOK / "pages" / f"{p['id']}.jpg"
        if src.exists():
            with Image.open(src) as im:
                im = im.convert("RGB"); im.thumbnail((150, 220), Image.LANCZOS)
                im.save(dest / f"{p['id']}.jpg", quality=72, optimize=True)
    print("thumbs:", len(list(dest.glob("*.jpg"))))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path)
    ap.add_argument("--signs", default="signs_v2")
    a = ap.parse_args()
    globals()["SIGNS_DIR"] = a.signs
    build_chains()
    build_thumbs()
    if a.images:
        import sys
        sys.path.insert(0, str(ROOT / "tools"))
        build_signs(a.images)

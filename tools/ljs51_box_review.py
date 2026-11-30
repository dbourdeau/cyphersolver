"""Contact sheets for checking the LJS 51 viewer's cipher boxes by eye.

    python tools/ljs51_box_review.py --out output/ljs51/box-review [--all]

The viewer boxes a chain on the lines its transcription names (decipher.json chainLines). Where a chain has none
on a page it falls back to the segmenter's own cipher/naskh call for the lines in the chain's recorded range;
those pages are the ones drawn here (--all draws every page with a chain). Each line in a chain's range is
outlined and numbered: solid green = boxed as cipher, dashed red = left out as naskh. A wrong call is fixed in
targets/ljs51corpus/viewer_overrides.json ({"lines": {"0084_0035": {"7": "arabic"}}}) and applied by
build_ljs51_viewer_analysis.py.
"""
import argparse, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "docs" / "ljs51-book"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    chains = json.loads((BOOK / "chains.json").read_text(encoding="utf-8"))
    signs = json.loads((BOOK / "signs.json").read_text(encoding="utf-8"))
    dec = json.loads((BOOK / "decipher.json").read_text(encoding="utf-8"))["pages"]
    labels = {p["id"]: p["label"] for p in json.loads((BOOK / "pages.json").read_text(encoding="utf-8"))}
    try:
        font = ImageFont.truetype("arial.ttf", 18); small = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        font = small = ImageFont.load_default()
    tiles = []
    for pid in sorted(chains):
        named = dec.get(pid, {}).get("chainLines", {})
        todo = [ch for ch in chains[pid] if a.all or ch["id"] not in named]
        if not todo:
            continue
        im = Image.open(BOOK / "pages" / f"{pid}.jpg").convert("RGB")
        W, H = im.size
        d = ImageDraw.Draw(im)
        for ch in todo:
            for lo, hi in ch["ranges"]:
                if lo is None:
                    continue
                for row in signs.get(pid, []):
                    if not lo <= row[0] <= hi:
                        continue
                    x0, y0, x1, y1 = (row[2][0] * W, row[2][1] * H, row[2][2] * W, row[2][3] * H)
                    cipher = row[1] == "cipher"
                    if cipher:
                        d.rectangle([x0, y0, x1, y1], outline=(0, 160, 60), width=3)
                    else:
                        for x in range(int(x0), int(x1), 12):
                            d.line([x, y0, min(x + 6, x1), y0], fill=(220, 30, 30), width=3)
                            d.line([x, y1, min(x + 6, x1), y1], fill=(220, 30, 30), width=3)
                    d.rectangle([x1 + 2, y0, x1 + 30, y0 + 20], fill=(0, 120, 50) if cipher else (200, 20, 20))
                    d.text((x1 + 5, y0 + 1), str(row[0]), fill="white", font=font)
        d.rectangle([0, 0, W, 26], fill=(20, 20, 20))
        d.text((6, 4), f"{pid}  {labels.get(pid, '')}  chains: {', '.join(c['id'] + ' ' + str(c['ranges']) for c in todo)}",
               fill="white", font=small)
        tiles.append(im.resize((540, 780)))
    for n in range(0, len(tiles), 4):
        sheet = Image.new("RGB", (1080, 1560), "white")
        for k, t in enumerate(tiles[n:n + 4]):
            sheet.paste(t, ((k % 2) * 540, (k // 2) * 780))
        sheet.save(a.out / f"sheet_{n // 4 + 1:02d}.jpg", quality=85)
    print(len(tiles), "pages on", (len(tiles) + 3) // 4, "sheets in", a.out)


if __name__ == "__main__":
    main()

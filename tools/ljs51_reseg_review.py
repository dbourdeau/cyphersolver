"""Before/after sheets of re-segmented LJS 51 lines, for checking by eye.

    python tools/ljs51_reseg_review.py --images output/ljs51 --new output/ljs51/signs_v3 --out output/ljs51/reseg-review

Each changed line is drawn twice from the master: the segmenter's boxes (signs_v2) above, the re-segmented boxes
below (green = sign, blue = divider), with the transcription's sign count.
"""
import argparse, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None


def draw(im, line, items, x0, y0):
    cr = im.crop((x0, y0, line["x1"] + 12, line["y1"] + 12)).copy()
    d = ImageDraw.Draw(cr)
    for it in items:
        b = it["box"]; col = (0, 160, 0) if it["kind"] == "sign" else (0, 90, 255)
        d.rectangle([b[0] - x0, b[1] - y0, b[2] - x0, b[3] - y0], outline=col, width=3)
    cr.thumbnail((1300, 170))
    return cr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--new", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--per", type=int, default=6)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for old in a.out.glob("sheet_*.jpg"):
        old.unlink()
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
    blocks, index = [], []
    for d in sorted(a.new.iterdir()):
        if not (d / "lines.json").exists():
            continue
        new = json.loads((d / "lines.json").read_text(encoding="utf-8"))["lines"]
        old = {l["index"]: l for l in json.loads((a.images / "signs_v2" / d.name / "lines.json").read_text(encoding="utf-8"))["lines"]}
        changed = [l for l in new if l.get("reseg")]
        if not changed:
            continue
        im = Image.open(a.images / "master" / f"0084_{d.name}.tif").convert("RGB")
        for L in changed:
            x0, y0 = max(0, L["x0"] - 12), max(0, L["y0"] - 12)
            before = draw(im, old[L["index"]], old[L["index"]].get("items", []), x0, y0)
            after = draw(im, L, L["items"], x0, y0)
            nb = sum(1 for it in L["items"] if it["kind"] == "sign")
            lab = f"0084_{d.name} line {L['index']} ({L['reseg']['chain']}): before {L['reseg']['from']} signs, after {nb}"
            blocks.append((lab, before, after))
            index.append(dict(page=f"0084_{d.name}", line=L["index"], chain=L["reseg"]["chain"], before=L["reseg"]["from"], after=nb,
                              sheet=len(blocks) // a.per + (1 if len(blocks) % a.per else 0)))
    for s in range(0, len(blocks), a.per):
        part = blocks[s:s + a.per]
        H = sum(b.height + c.height + 34 for _, b, c in part)
        sheet = Image.new("RGB", (1300, H), "white"); dr = ImageDraw.Draw(sheet); y = 0
        for lab, b, c in part:
            dr.text((4, y + 2), lab + "   (upper: before, lower: after)", fill="black", font=font)
            sheet.paste(b, (0, y + 22)); sheet.paste(c, (0, y + 24 + b.height)); y += b.height + c.height + 34
            dr.line([0, y - 4, 1300, y - 4], fill=(180, 180, 180), width=2)
        sheet.save(a.out / f"sheet_{s // a.per + 1:03d}.jpg", quality=82)
    (a.out / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
    print(len(blocks), "changed lines on", (len(blocks) + a.per - 1) // a.per, "sheets in", a.out)


if __name__ == "__main__":
    main()

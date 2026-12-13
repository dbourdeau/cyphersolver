"""Check the proposed raven name and measure the zigzags. Pillow only for images."""
import csv
from pathlib import Path
import sys

HERE = Path(__file__).parent
LEVELS = (100, 125, 150, 175, 200)


def bands():
    for stem in ("resins", "incense"):
        with (HERE / (stem + ".tsv")).open(encoding="utf8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                yield row["band"] + "." + row["index"], row


def components(im, level):
    """Bounding boxes of eight-connected ink inside the local crop."""
    ink = {(i % im.width, i // im.width)
           for i, value in enumerate(im.convert("L").tobytes()) if value < level}
    while ink:
        pixels = [ink.pop()]
        for x, y in pixels:
            for u in range(x-1, x+2):
                for v in range(y-1, y+2):
                    if (u, v) in ink:
                        ink.remove((u, v))
                        pixels.append((u, v))
        xs, ys = zip(*pixels)
        yield min(xs), min(ys), max(xs)+1, max(ys)+1


def nearest(crop, level):
    choices = []
    for left, top, right, bottom in components(crop, level):
        if min(right-left, bottom-top) >= 12:
            dist = (left+right-crop.width)**2 + (top+bottom-crop.height)**2
            choices.append((dist, (left, top, right, bottom)))
    return min(choices)[1]


def measure(folder, selected):
    from PIL import Image, ImageDraw
    sheet = Image.new("RGB", (650, 360), "white")
    draw = ImageDraw.Draw(sheet)
    print("position", *LEVELS, sep="\t")
    for i, (ref, row) in enumerate(selected):
        x, y = int(row["x"]), int(row["y"])
        with Image.open(folder / (ref[0]+".jpg")) as im:
            assert im.size == (1500, {"G": 476, "H": 453, "B": 629}[ref[0]])
            crop = im.crop((x-60, y-70, x+60, y+70)).convert("RGB")
        boxes = [nearest(crop, level) for level in LEVELS]
        heights = [b-t for _, t, _, b in boxes]
        print(ref, *heights, sep="\t")
        l, t, r, b = boxes[LEVELS.index(150)]
        ImageDraw.Draw(crop).rectangle((l-1, t-1, r, b), outline="red")
        u, v = 5 + 130*(i % 5), 5 + 180*(i // 5)
        draw.text((u, v), f"{ref}   {b-t} px", fill="black")
        sheet.paste(crop, (u, v+18))
    sheet.save(folder / "raven.png")


if __name__ == "__main__":
    rows = dict(bands())
    old = "".join(r["reading"] for ref, r in rows.items() if ref.startswith("G"))
    assert old == "ريشنسروكركيوغرابنويي"
    assert rows["G2.3"]["shape"] == rows["G2.4"]["shape"] == "curl"
    proposal = old[:-2] + rows["B2.2"]["trial"] + old[-1]
    assert proposal == "ريشنسروكركيوغرابنوحي"
    print(old, "->", proposal, file=sys.stderr)
    if len(sys.argv) == 2:
        measure(Path(sys.argv[1]), [(ref, r) for ref, r in rows.items()
                if ref.startswith(("G", "H", "B2.")) and
                r.get("shape", r.get("sign")) in {"curl", "bolt"}])

"""Compare all nine first-hand ◊ signs with short ^ signs and the clear diray."""
import csv
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parents[1]
# View, physical line, position including dividers, centre in the half-size view.
POINTS = [
    (165, 8, 23, 1631, 1053), (165, 9, 6, 839, 1125), (166, 15, 19, 3450, 2476),
    (167, 4, 15, 1471, 901), (167, 5, 19, 1758, 1012), (167, 13, 25, 2072, 1774),
    (167, 15, 12, 1241, 1994), (167, 17, 21, 1792, 2201), (167, 22, 6, 886, 2727),
    (165, 8, 3, 731, 1030), (166, 15, 23, 3686, 2465), (167, 2, 15, 1306, 697),
    (167, 3, 12, 1258, 786), (167, 3, 22, 1863, 797), (167, 12, 2, 635, 1707),
    (167, 18, 3, 720, 2317),
]


def check():
    views = {"f158v": 165, "f160r": 166, "f160v": 167, "f160v-end": 167}
    key = json.loads((BASE / "key_hand1_v3.json").read_text())
    assert key["^"] == "i" and "◊" not in key
    sites, signs, text = set(), {}, {}
    for path in sorted(BASE.glob("f1*/lines.tsv")):
        folio = path.parent.name
        with path.open() as src:
            rows = list(csv.DictReader(src, delimiter="\t"))
        for row in rows:
            n = int(row["line"])
            tokens = row["signs"].split()
            for i, s in enumerate(tokens, 1):
                if s == "◊":
                    sites.add((views[folio], n, i))
                if folio in views:
                    signs[views[folio], n, i] = s
            text[folio, n] = "".join(key.get(s, "?") if s != "◊" else "i" for s in tokens)
        if folio in views:
            words = " ".join(r["reading"] for r in rows).split()
            assert words == (path.parent / "reading_fr.txt").read_text().split()
            entry = next(e for e in json.loads((BASE / "profile.json").read_text())["outcome"]["texts"]
                         if e.get("reading") == f"{folio}/reading_fr.txt")
            holes = sum("[" in w for w in words)
            assert (len(words), holes) == (entry["cipher_words"], entry["holes"])
            assert round(1-holes/len(words), 6 if folio == "f160v" else 3) == entry["read_share"]
            print(folio, len(words)-holes, "/", len(words))
    assert sites == {p[:3] for p in POINTS[:9]}
    for j, point in enumerate(POINTS):
        assert signs[point[:3]] == ("◊" if j < 9 else "^")
    for p in POINTS[:9]:
        folio = next(f for f, v in views.items() if v == p[0] and (f, p[1]) in text)
        print(p[:3], text[folio, p[1]])
    # Test the interlinear spelling locally. Keep the key and raw replay intact.
    for line, start, expected in [(8, 21, "moyrenc"), (9, 5, "cyenclos")]:
        run = [signs[165, line, i] for i in range(start, start + len(expected))]
        assert "".join("y" if s == "◊" else key[s] for s in run) == expected
    assert "dici" in text["f158v", 7][-1:] + text["f158v", 8][:3]
    first = text["f160v-end", 21] + text["f160v-end", 22]
    second = (BASE / "f208v/decryption.tsv").read_text().splitlines()[7]
    assert "bienvousdiraiie" in first and "bienvousdiraiie" in second
    assert "clear-Je clear-vous clear-diray" in (BASE / "f161r/lines.tsv").read_text()
    assert "ducdesauoie" in text["f160v", 5] and "ducdesauoie" in text["f161r", 14]
    assert "auecluiet" in text["f160r", 15]
    assert "moien" in text["f160v", 15] and "moien" in (BASE / "f207v/decryption.tsv").read_text()


def images(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True)
    pages = {}
    for v in (165, 166, 167, 217):
        code = "btv1b9063927n" if v == 217 else "btv1b90639282"
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{code}/f{v}/full/pct:50/0/default.jpg"
        path = folder / f"{v}.jpg"
        if not path.exists():
            subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(path)], check=True)
        pages[v] = Image.open(path).convert("L")
    out = Image.new("L", (920, 940), 255)
    draw = ImageDraw.Draw(out)
    for j, (v, n, i, x, y) in enumerate(POINTS):
        a, b = j % 8 * 115, j // 8 * 142
        out.paste(pages[v].crop((x-30, y-29, x+30, y+29)).resize((110, 102)), (a, b))
        draw.text((a+18, b+106), f"{v}.{n}.{i}", fill=0)
    for j, (v, x, y) in enumerate([(167, 500, 2675), (217, 1180, 1495), (167, 3210, 995),
                                    (167, 1160, 940), (167, 2760, 1560)]):
        out.paste(pages[v].crop((x, y, x+900, y+130)), (10, 284+130*j))
    out.save(folder / "diamonds.png")
    pair = Image.new("L", (600, 212), 255)
    for row, (_, _, _, x, y) in enumerate(POINTS[:2]):
        pair.paste(pages[165].crop((x-255, y-74, x+345, y+32)), (0, row*106))
    pair.save(folder / "moyrenc.png")


if __name__ == "__main__":
    check()
    if len(sys.argv) == 2:
        images(Path(sys.argv[1]))

"""Compare the old P2 labels with the second hand's four 7o signs."""
import csv
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parents[1]
# IIIF image region, then half-open crop in the returned JPEG.
SITES = {
    "158r.4": (164, "4850,1330,1800,380", (371, 39, 445, 104)),
    "158r.11": (164, "6780,2530,1600,560", (346, 4, 412, 94)),
    "207r.17": (215, "7710,4380,980,345", (204, 33, 301, 108)),
    "209r.6": (217, "7000,1610,1110,345", (202, 65, 285, 132)),
    "209r.10": (217, "6580,2240,1290,345", (283, 50, 353, 120)),
    "209r.21": (217, "6940,4020,1140,350", (248, 35, 324, 100)),
}


def images(folder):
    folder.mkdir(exist_ok=True)
    from PIL import Image, ImageOps
    strip = Image.new("L", (720, 120), 255)
    for i, (site, (view, region, box)) in enumerate(SITES.items()):
        ark = "btv1b90639282" if view == 164 else "btv1b9063927n"
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{view}/{region}/max/0/default.jpg"
        print(site, url)
        path = folder / (site + ".jpg")
        if not path.exists():
            subprocess.run(["curl", "-fsSL", url, "-o", str(path)], check=True)
        im = Image.open(path).convert("L")
        assert im.size == tuple(int(x)//2 for x in region.split(",")[2:])
        strip.paste(ImageOps.pad(im.crop(box), (110, 110), color=255), (120*i+5, 5))
    if all((folder / (s+".jpg")).exists() for s in SITES):
        strip.save(folder / "comparison.png")


def check():
    old = (BASE / "f158/read1.txt").read_text().splitlines()
    assert [row[:3] for row in old if row.startswith("L") and "P2" in row.split()] == ["L04", "L11"]
    found = []
    for p in sorted(BASE.glob("f*/lines.tsv")):
        with p.open(encoding="utf8") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        for row in rows:
            signs = row["signs"].split()
            for i, s in enumerate(signs):
                if s in {"P2", "7o"}:
                    site = p.parent.name[1:] + "." + str(int(row["line"]))
                    found.append(site)
                    print(site, i+1, signs[i-3:i+4], row["reading"])
        if p.parent.name == "f158r":
            assert "6 5 L / T X w L" in rows[10]["signs"]
            words = " ".join(r["reading"] for r in rows).split()
            assert words == (p.parent / "reading_fr.txt").read_text().split()
            entry = next(t for t in json.loads((BASE / "profile.json").read_text())["outcome"]["texts"]
                         if t.get("reading") == "f158r/reading_fr.txt")
            holes = sum("[" in w for w in words)
            assert (len(words), holes) == (entry["cipher_words"], entry["holes"])
            assert round(1-holes/len(words), 3) == entry["read_share"]
    assert set(found) == set(SITES) - {"158r.11"} and len(found) == 5
    replay = [sys.executable, BASE / "f161v/replay.py", "--folio", "f158r"]
    plain = subprocess.check_output(replay, text=True)
    assert plain == (BASE / "f158r/decryption.tsv").read_text()
    assert "eril[14][P2]ceilpeut" in plain
    assert "er[qui?]l[fait][tout?]ce[qui?]lpeut" in subprocess.check_output(replay+["--proposed"], text=True)


if __name__ == "__main__":
    check()
    if len(sys.argv) == 2:
        images(Path(sys.argv[1]))

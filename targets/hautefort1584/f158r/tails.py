"""Test the proposed tt across the first hand. See f158-enclosure.md."""
import csv
import gzip
import json
from pathlib import Path
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parents[1]
# Coordinates are half-open in the IIIF JPEG. The mars image supplies two examples.
DETAILS = [
    (164, "7630,4820,780,430", "end", [(168, 62, 220, 120)]),
    (164, "4760,5070,1030,440", "start", [(89, 111, 160, 186)]),
    (166, "5100,5040,1220,420", "com", [(348, 81, 413, 164)]),
    (167, "3430,3100,900,530", "att", [(250, 104, 324, 179)]),
    (165, "3650,660,795,515", "pou", [(289, 112, 349, 185)]),
    (166, "5060,3340,1050,420", "mes", [(85, 112, 145, 172)]),
    (167, "6010,3470,1820,400", "mars", [(335, 146, 398, 200), (775, 147, 848, 200)]),
    (164, "7280,2980,176,136", "mon", [(11, 4, 77, 64)]),
]


def images(folder):
    from PIL import Image, ImageOps
    folder.mkdir(exist_ok=True)
    strip = Image.new("L", (1080, 120), 255)
    i = 0
    for view, region, name, boxes in DETAILS:
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f{view}/{region}/max/0/default.jpg"
        path = folder / (name + ".jpg")
        if not path.exists():
            subprocess.run(["curl", "-fsSL", url, "-o", str(path)], check=True)
        im = Image.open(path).convert("L")
        for box in boxes:
            strip.paste(ImageOps.pad(im.crop(box), (110, 110), color=255), (120*i+5, 5))
            i += 1
    strip.save(folder / "tails.png")


def main():
    key = json.loads((BASE / "key_hand1_v3.json").read_text())
    with gzip.open(BASE.parents[1] / "lang/lexicons/fr.json.gz") as f:
        lex = json.load(f)
    signs = {}
    sites = []
    for p in sorted(BASE.glob("f1*/lines.tsv")):
        with p.open(encoding="utf8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                loc = p.parent.name, int(row["line"])
                signs[loc] = row["signs"].split()
                for i, token in enumerate(signs[loc], 1):
                    if token in ("y", "Z"):
                        sites.append((*loc, i, token))
    print(sites)
    assert len(sites) == 8
    frames = [
        signs["f158r", 24][-2:] + signs["f158r", 25][:2],
        signs["f160r", 16][4:11],
        signs["f160v", 12][-4:] + signs["f160v", 13][:4],
        signs["f158v", 1][-1:] + signs["f158v", 2][:5],
    ]
    answers = []
    for frame, expected in zip(frames, ["n?_e", "comba_e", "a_endent", "_oulse"]):
        mask = "".join("_" if t in ("Z", "y") else key.get(t, "?") for t in frame)
        assert mask == expected, mask
        rx = re.compile(mask.replace("?", ".").replace("_", "([a-z]{1,2})"))
        hits = {w: m[1] for w in lex if (m := rx.fullmatch(w))}
        answers.append(set(hits.values()))
        print(mask, len(hits), list(hits) if len(hits) < 10 else "see intersection below")
    common = set.intersection(*answers[:3])
    print("first three", common, "including the fourth", common & answers[3])
    print("n? + common + e", [w for w in lex if any(re.fullmatch("n."+s+"e", w) for s in common)])


if __name__ == "__main__":
    main()
    if len(sys.argv) == 2:
        images(Path(sys.argv[1]))

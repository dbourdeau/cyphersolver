"""Check the two forms called v and extract the comparison sheet from Gallica."""
from collections import Counter
import csv
import json
from pathlib import Path
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parent
with (BASE / "hooks.tsv").open() as src:
    HOOKS = {(r["folio"], r["line"], int(r["position"])): r
             for r in csv.DictReader(src, delimiter="\t")}
VALUES = {"low": "qui", "steep": "z"}


def check():
    key = json.loads((BASE / "key_hand1_v3.json").read_text())
    assert key["v"] == "i"
    assert json.loads((BASE / "key_hand2.json").read_text())["v"] == "qui"
    entries = json.loads((BASE / "profile.json").read_text())["outcome"]["texts"]
    found, counts, texts = set(), Counter(), {}
    for path in sorted(BASE.glob("f1*/lines.tsv")):
        f = path.parent.name
        with path.open() as src:
            rows = list(csv.DictReader(src, delimiter="\t"))
        words = " ".join(r["reading"] for r in rows)
        assert words.split() == (path.parent / "reading_fr.txt").read_text().split()
        tokens = re.sub("⟨.*?⟩", "", words).split()
        holes = sum("[" in w for w in tokens)
        entry = next(e for e in entries if e.get("reading") == f + "/reading_fr.txt")
        assert (len(tokens), holes) == (entry["cipher_words"], entry["holes"])
        assert round(1-holes/len(tokens), 6 if f == "f160v" else 3) == entry["read_share"]
        print(f, len(tokens)-holes, "/", len(tokens))
        args = [sys.executable, BASE / "f161v/replay.py", "--folio", f]
        assert subprocess.check_output(args, text=True) == (path.parent / "decryption.tsv").read_text()
        proposal = subprocess.check_output(args + ["--proposed"], text=True)
        for row in rows:
            line = row["line"]
            signs = row["signs"].split()
            text = []
            for i, sign in enumerate(signs, 1):
                if sign != "v":
                    text.append(key.get(sign, "" if sign == "/" else "?"))
                    continue
                loc = f, line, i
                found.add(loc)
                form = HOOKS[loc]["form"]
                text.append(VALUES[form])
                counts[form, signs[i] if form == "low" else ""] += 1
            texts[f, line] = "".join(text)
            if "v" in signs:
                print(f, line, texts[f, line])
        assert proposal.count("[qui?]") == sum(k[0] == f and v["form"] == "low" for k, v in HOOKS.items())
        assert proposal.count("[z?]") == sum(k[0] == f and v["form"] == "steep" for k, v in HOOKS.items())
    assert found == set(HOOKS) and len(found) == 34
    assert texts["f161v", "06"].endswith("souuenes")
    assert "aumoings" in texts["f161v", "07"]
    assert "seulzmon?ruze" in texts["f158r", "17"]
    assert "huguenotz" in texts["f161r", "10"] + texts["f161r", "11"]
    assert "huguenotz" in texts["f161v", "05"]
    assert "linquisition" in texts["f161r", "11"] + texts["f161r", "12"]
    assert "fauxbourz" in texts["f161r-end", "24"]
    assert "fauxbourz" in texts["f161v", "01"] + texts["f161v", "02"]
    assert texts["f161v", "08"].endswith("e") and texts["f161v", "09"].startswith("tquiloeur")
    assert "etquil" in texts["f161r", "09"] and "etquil" in texts["f161r-end", "22"]
    assert counts["low", "W"] == 16 and counts["steep", ""] == 11
    assert "promectz" in texts["f158r", "23"]
    assert "gensdesestastz" in texts["f158r", "22"] + texts["f158r", "23"]
    assert "lesextraictzdes" in texts["f158v", "09"]
    print(counts)


def images(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True)
    pages = {}
    for v in (164, 165, 166, 167, 168, 216):
        code = "btv1b9063927n" if v == 216 else "btv1b90639282"
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{code}/f{v}/full/pct:50/0/default.jpg"
        path = folder / f"{v}.jpg"
        if not path.exists():
            subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(path)], check=True)
        pages[v] = Image.open(path).convert("L")
    out = Image.new("L", (960, 1164), 255)
    draw = ImageDraw.Draw(out)
    tiles = [(f"{f[1:]}.{n}.{i}", int(r["view"]), int(r["x"]), int(r["y"]))
             for (f, n, i), r in HOOKS.items()]
    for n, x, y in [(4, 2902, 1354), (6, 2874, 1504), (9, 2756, 1732), (12, 3402, 1996)]:
        tiles.append((f"208r.{n}", 216, x, y))
    for j, (label, view, x, y) in enumerate(tiles):
        a, b = j % 6 * 160, j // 6 * 144
        tile = pages[view].crop((x-42, y-34, x+42, y+34))
        out.paste(tile.resize((150, 120)), (a+5, b))
        draw.text((a+32, b+121), label, fill=0)
    out.paste(pages[164].crop((3220, 1802, 4090, 1952)), (40, 1010))
    out.save(folder / "hooks.png")


if __name__ == "__main__":
    check()
    if len(sys.argv) == 2:
        images(Path(sys.argv[1]))

"""Audit further Paris bands against the frozen A-C trial. No network required."""
from pathlib import Path
import sys

import incense

# Each tuple gives the Gallica view, native crop and returned height at width 1500.
CROPS = {
    "D": (62, "2410,2800,1550,470", 455),
    "E": (72, "765,1860,1570,730", 697),
    "G": (46, "2460,2980,1650,524", 476),
    "H": (46, "770,2850,1690,510", 453),
    "I": (46, "770,975,1670,475", 427),
}

# Right to left. Keep the two lists on E separate. Each label ends in its x centre.
BANDS = """
D1 280 pair1265 wave1190 two1126 three1085 bow1040 pair991 eye948 flag887 three847 bow806 pair751 comb710 pair657 staff609 rake558 arch519 slash478 wedge424 bent389 flag328
E1 185 drop339 curl294 scoop235 fork174 pair119 arch71
E2 280 box1442 plus1395 flag1348 three1293 wave1219 tail1140 pair1099 drop1043 flag994 arch944 plus904 wedge846 bent805 rake754 pair695 scoop640 pair589 three551
E3 545 box248 arch203 box157 plus119 flag69
E4 640 three1476 wave1422 tail1370 pair1327 eye1276 cross1220 three1167 staff1112 pair1074 comb1032 pair986 drop931 flag875 arch826 plus781 wedge729 bent681 rake628 pair574 teeth518 scoop463 tail402 plus361 comb315 three258
G1 171 pin1020 curl978 marked932 flag884 comb842 pin786 pair734 wave666 pin604 wave529 curl463 pair407 scoop350 pin296 plus252 box178
G2 308 flag311 pair280 curl236 curl204
H1 255 x1440 three1402 flag1365 pair1313 drop1269 curl1228 scoop1177 fork1128 pair1069 arch1024 block970 plus939 flag896 three852 wave799 pin746
I1 187 pair1442 drop1395 rake1352 arch1309 plus1271 wedge1227 bent1199 flag1164
"""

# Keep additional shape assignments distinct from the earlier A-C trial.
EXTRA = dict(drop="م", rake="ق", wedge="ز", bent="ر", pin="ر", marked="ش",
             curl="ي", fork="ه", two="ن", block="ب")
# Position-specific proposals. These are NOT general substitutions.
LOCAL = {
    ("C1", 15): "م", ("C1", 16): "ق",
    ("D1", 14): "م", ("D1", 17): "ا", ("D1", 20): "ق",
    ("E1", 3): "ع", ("E2", 9): "ق", ("E2", 16): "ع",
    ("E4", 6): "ن", ("E4", 8): "ل", ("E4", 13): "ق",
    ("G1", 13): "غ", ("H1", 7): "ع", ("I1", 8): "ق",
}


def data():
    for ref, i, x, y, name in incense.rows():
        if ref == "C1" and 15 <= i <= 21:
            yield ref, i, x, y, name
    for line in BANDS.strip().splitlines():
        ref, y, *tokens = line.split()
        last = 1500
        for i, token in enumerate(tokens, 1):
            name = token.rstrip("0123456789")
            x = int(token[len(name):])
            assert 0 < x < last and 0 < int(y) < CROPS[ref[0]][2]
            last = x
            yield ref, i, x, int(y), name


def audit():
    table = ["band\tindex\tx\ty\tshape\told\textended\tlocal\treading"]
    used = set()
    strings = {}
    for ref, i, x, y, name in data():
        old = incense.TRIAL.get(name, "?")
        extended = EXTRA.get(name, old)
        local = LOCAL.get((ref, i), ".")
        read = extended if local == "." else local
        if local != ".":
            assert local != extended
            used.add((ref, i))
        strings.setdefault(ref, []).append(read)
        table.append(f"{ref}\t{i}\t{x}\t{y}\t{name}\t{old}\t{extended}\t{local}\t{read}")
    assert used == set(LOCAL)
    full = {k: "".join(v) for k, v in strings.items()}
    for k, s in full.items():
        print(k, s)
    for ref in ("C1", "D1", "E2", "E4", "I1"):
        assert full[ref].count("مقلازرق") == 1, ref
    assert full["G1"] == "ريشنسروكركيوغراب"
    assert full["E1"] + full["E2"] == "ميعهولباندكرومقلازرقوعود"
    assert full["H1"].endswith("ميعهولباندكر")
    return "\n".join(table)+"\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    page = Image.new("RGB", (1500, sum(h+60 for _, _, h in CROPS.values())), "white")
    draw = ImageDraw.Draw(page)
    y0 = 0
    for label, (view, region, height) in CROPS.items():
        im = Image.open(folder / (label+".jpg"))
        if im.size != (1500, height):
            raise ValueError(label)
        draw.text((10, y0), f"{label}  BnF Arabe 2764, Gallica {view}, {region}", fill="black")
        y0 += 25
        page.paste(im, (0, y0))
        for ref, i, x, y, name in data():
            if ref[0] == label:
                draw.text((x-6, y0+y+38), str(i), fill="red")
        y0 += height+35
    page.save(folder/"resins.png")


if __name__ == "__main__":
    result = audit()
    target = Path(__file__).with_suffix(".tsv")
    if sys.argv[1:] == ["--write"]:
        target.write_text(result, encoding="utf8")
    else:
        assert result == target.read_text(encoding="utf8")
        if len(sys.argv) == 2:
            sheet(Path(sys.argv[1]))

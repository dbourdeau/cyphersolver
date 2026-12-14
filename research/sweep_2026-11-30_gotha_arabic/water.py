"""Print the diplomatic comparison. Pass a scan directory for a local sheet."""
import sys
from pathlib import Path

# Independent visual inventories in reading order, approximate horizontal centres.
G = "X bar bar bar bar peak ayn bar bar nine bar ta ayn nine X".split()
P = "X bar bar bar bar peak ayn X bar bar nine bar ta ayn nine X".split()
GX = [919, 888, 877, 865, 843, 814, 766, 727, 713, 679, 653, 595, 554, 520, 482]
PX = [1231, 1205, 1182, 1160, 1142, 1118, 1066, 1009, 976, 951, 929, 887, 844, 792, 762, 718]


def deletion_sites(short, long):
    return [i for i in range(len(long)) if long[:i] + long[i+1:] == short]


def sheet(folder):
    from PIL import Image, ImageDraw
    scans = {}
    for name in ("218", "239", "240", "last", "p63"):
        im = Image.open(folder / (name + ".jpg"))
        expected = {"last": (1500, 368), "p63": (2432, 2112)}.get(name, (1836, 2580))
        if im.size != expected:
            raise ValueError((name, im.size, expected))
        scans[name] = im
    out = Image.new("RGB", (1500, 1770), "white")
    draw = ImageDraw.Draw(out)
    for name, box, xs, y in [
        ("218", (430, 1540, 965, 1660), GX, 30),
        ("last", (665, 175, 1280, 340), PX, 210),
    ]:
        crop = scans[name].crop(box)
        draw.text((20, y-22), name + ".jpg", fill="black")
        out.paste(crop, (20, y))
        for i, x in enumerate(xs):
            n = i + 1 + (name == "218" and i >= 7)
            u = 20 + x - box[0]
            draw.line((u, y-10, u, y), fill="red")
            draw.text((u-5, y+crop.height), str(n), fill="red")
    for name, box, x, y in [
        ("239", (735, 430, 1710, 2090), 10, 430),
        ("240", (80, 390, 1040, 1510), 755, 430),
        ("p63", (375, 1155, 1230, 1590), 745, 1300),
    ]:
        crop = scans[name].crop(box)
        crop.thumbnail((730, 1320))
        draw.text((x, y-20), name + ".jpg", fill="black")
        out.paste(crop, (x, y))
    out.save(folder / "water.png")


if __name__ == "__main__":
    assert len(G) == len(GX) and len(P) == len(PX)
    assert deletion_sites(G, P) == [7]
    a, b = ([s for s in row if s != "bar"] for row in (G, P))
    assert deletion_sites(a, b) == [3]
    print("column\tshape\tGotha218_x\tParis_last_x")
    for i, (s, g, p) in enumerate(zip(P, GX[:7]+[None]+GX[7:], PX), 1):
        print(i, s, g or "-", p, sep="\t")
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))

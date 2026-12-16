"""Make a local comparison sheet from the four public scans. Requires Pillow."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

# Pixel coordinates on the images in sherds.md, from the top left.
# Each run goes right to left. Keep disputed pairs and gaps visible.
RUNS = [
    ("third heading and first group", (128, 810, 610, 910), (1217, 1010, 1580, 1090)),
    ("zigzag and adjacent strokes", (850, 928, 974, 1040), (1320, 1012, 1427, 1087)),
    ("three tips", (754, 924, 871, 1028), (1218, 1009, 1324, 1096)),
    ("box", (659, 925, 761, 1016), (1911, 1091, 2007, 1156)),
    ("cross with loops or hooks", (581, 936, 666, 1028), (1871, 1092, 1917, 1170)),
    ("paired bars", (467, 926, 589, 1004), (1787, 1091, 1874, 1159)),
    ("cross with feet", (372, 929, 474, 1009), (1711, 1090, 1793, 1157)),
    ("double crossbar", (309, 945, 374, 1010), (1664, 1088, 1714, 1158)),
    ("fork below bar", (139, 922, 305, 1034), (1605, 1094, 1676, 1156)),
    ("possible gate, fan and stop", (644, 1035, 917, 1136), (1386, 1089, 1607, 1167)),
    ("loops and diagonal", (456, 1049, 644, 1142), (1245, 1075, 1386, 1163)),
    ("gate and facing angles", (226, 1034, 460, 1138), (1854, 1162, 2010, 1228)),
    ("stacked shape between uprights", (123, 1034, 234, 1139), (1766, 1157, 1855, 1225)),
    ("bent stroke over bars", (867, 1137, 987, 1238), (1706, 1152, 1775, 1223)),
    ("following Arabic", (136, 1142, 870, 1255), (1232, 1158, 1710, 1227)),
]


def compare(folder, output):
    scans = []
    for name, size in (("77", (1836, 2580)), ("217", (1836, 2580)),
                       ("218", (1836, 2580)), ("par", (2432, 2112))):
        im = Image.open(folder / (name + ".jpg"))
        if im.size != size:
            raise ValueError(f"{name}: expected {size}, got {im.size}")
        scans.append(im)
    a, b, g, p = scans
    sheet = Image.new("RGB", (1610, 560 + 140 * len(RUNS)), "white")
    draw = ImageDraw.Draw(sheet)
    draw.text((10, 5), "Gotha, Ms. orient. A 1299, 36r and 106r", fill="black")
    draw.text((820, 5), "BnF, Arabe 2764, Gallica view 76, right", fill="black")
    for im, box, x, y in [(a, (850, 1360, 1640, 1540), 10, 28),
                          (a, (850, 1670, 1640, 1810), 10, 210),
                          (b, (870, 1260, 1660, 1400), 10, 350),
                          (p, (1240, 526, 2030, 678), 820, 350)]:
        sheet.paste(im.crop(box), (x, y))
    draw.text((10, 505), "Gotha 106v", fill="black")
    for i, (label, left, right) in enumerate(RUNS, 1):
        y = 530 + (i-1)*140
        draw.text((10, y), f"{i}. {label}", fill="black")
        sheet.paste(g.crop(left), (10, y+19))
        sheet.paste(p.crop(right), (820, y+19))
    sheet.save(output)


if __name__ == "__main__":
    compare(Path(sys.argv[1]), sys.argv[2])

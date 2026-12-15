"""Compare the two faces of BnF fr. 15567 f. 158 at the proposed m in aimons."""
import csv
from pathlib import Path
import sys

import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw

# Half-size view 165, offsets from (570,330). All 8 and D sites in line order.
POINTS = [
    [(453,75),(925,97),(1089,103)],
    [(359,155),(845,173),(1217,191)],
    [(778,258),(1086,273)],
    [(524,348),(1321,366)],
    [(517,427),(1055,449)],
    [(268,513),(473,517),(1078,544),(1420,545)],
    [(125,601),(309,618),(530,609),(763,615),(1494,624)],
    [(297,687),(529,703),(643,711),(862,710),(965,719),(1142,711)],
    [(44,779),(314,784),(666,785),(1216,791)],
    [(53,875),(1063,889)],
    [],
]


def loops(folder, page):
    with Path(__file__).with_name("lines.tsv").open() as source:
        lines = [r["signs"].split() for r in csv.DictReader(source, delimiter="\t")]
    assert lines[5][:8] == "20 4 H D 5 L S D".split()
    sheet = Image.new("L", (880,780), 255)
    draw = ImageDraw.Draw(sheet)
    i = 0
    for n,(line,row) in enumerate(zip(lines,POINTS,strict=True),1):
        labels = [(k,s) for k,s in enumerate(line,1) if s in ("8","D")]
        for (k,s),(x,y) in zip(labels,row,strict=True):
            x += 570
            y += 330
            a,b = i%8*110, i//8*156
            tile = page.crop((x-26,y-35,x+26,y+30))
            sheet.paste(tile.resize((104,130)),(a,b))
            draw.text((a,b+132),f"{n}.{k} {s}",fill=0)
            i += 1
    sheet.save(folder / "loops158v.png")


def contrast(page):
    return cv.GaussianBlur(page,(0,0),6).astype("float32") - page


def match(front, weak, radius):
    r = radius
    patch = weak[840-r:840+r,840-r:840+r]
    area = front[620-r:1060+r,620-r:1060+r]
    results = []
    for angle in range(-5,6):
        matrix = cv.getRotationMatrix2D((r,r),angle,1)
        pattern = cv.warpAffine(patch,matrix,patch.shape)
        scores = cv.matchTemplate(area,pattern,cv.TM_CCORR_NORMED)
        _,score,_,(x,y) = cv.minMaxLoc(scores)
        results.append((score,x-220,y-220,angle))
    return max(results)


def main(folder):
    front = cv.imread(str(folder/"164.jpg"),0)[:,::-1].copy()
    back = cv.imread(str(folder/"165.jpg"),0)
    assert front.shape == (3446,4397) and back.shape == (3444,4398)
    loops(folder,Image.fromarray(back))
    strong, weak = contrast(front), contrast(back)
    mask = cv.dilate((weak>24).astype("uint8"),np.ones((9,9),dtype="uint8"))
    weak[mask>0] = 0
    weak = np.clip(weak,-8,12)
    # Exclude 6.4 and the two faint legs from the registration.
    weak[795:890,795:885] = 0
    for radius in (110,128,160,180,220):
        score,dx,dy,angle = match(strong,weak,radius)
        matrix = cv.getRotationMatrix2D((840,840),angle,1)
        matrix[:,2] += (dx,dy)
        matrix[:,2] += matrix[:,:2] @ np.array([780,780])
        crop = cv.warpAffine(front,matrix,(120,120),flags=cv.WARP_INVERSE_MAP|cv.INTER_LINEAR)
        # The two legs and intervening paper above the loop, before ink overlaps.
        medians = [round(float(np.median(crop[29:35,x:x+3]))) for x in (47,52,57)]
        print(radius,round(score,4),dx,dy,angle,*medians)
        if radius == 128:
            pair = np.hstack((back[780:900,780:900],crop))
            Image.fromarray(pair).resize((960,480)).save(folder/"aimons.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]))

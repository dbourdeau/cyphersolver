"""Check the sixteen former dividers on both faces of 158 against the steep hooks."""
import csv
from pathlib import Path
import sys

import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
# Half-size images of BnF fr. 15567, views 164 and 165.
CENTRES = [(3462,464),(2926,898),(3335,904),(3204,995),(3383,1074),
           (3476,1163),(3878,1142),(3756,1306),(2740,1463),(3387,1716),
           (3619,1896),(2702,2095),(2980,2349),(2728,2451),(3336,2441),
           (1681,1120)]
ENDS = {("f158r",23,16), ("f158v",9,24)}


def main(folder):
    places = []
    restored = set()
    for folio in ("f158r","f158v"):
        with (HERE.parent / folio / "lines.tsv").open() as f:
            for row in csv.DictReader(f, delimiter="\t"):
                for k,s in enumerate(row["signs"].split(),1):
                    loc = folio,int(row["line"]),k
                    if loc in ENDS and s == "v":
                        restored.add(loc)
                    if s == "/" or loc in ENDS:
                        places.append(loc)
    assert restored == ENDS
    pages = {p: Image.open(folder/f"{v}.jpg").convert("L")
             for p,v in (("f158r",164),("f158v",165))}
    out = Image.new("L",(800,260),255)
    draw = ImageDraw.Draw(out)
    for j,(loc,(x,y)) in enumerate(zip(places,CENTRES,strict=True)):
        folio,n,k = loc
        tile = pages[folio].crop((x-40,y-40,x+40,y+40))
        a,b = j%8*100,j//8*130
        out.paste(tile,(a+10,b))
        draw.text((a+5,b+83),f"{folio}.{n}.{k}",fill=0)
        scores = []
        for cutoff in (175,185,195):
            _,lab,stats,centres = cv.connectedComponentsWithStats(
                (np.asarray(tile)<cutoff).astype("uint8"))
            keep = [i for i in range(1,len(stats)) if stats[i,4]>60]
            i = min(keep,key=lambda i: sum((centres[i]-40)**2))
            yy,xx = np.where(lab==i)
            scores.append(round(float(np.corrcoef(xx,yy)[0,1]),2))
        print(*loc,*scores)
        draw.text((a+5,b+98),str(scores[1]),fill=0)
    out.save(folder/"dividers.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]))

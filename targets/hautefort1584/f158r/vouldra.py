"""Compare every q and 9 on BnF fr. 15567 f. 158r with the first reading of 15.23."""
import csv
from pathlib import Path
from statistics import median
import sys

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
# Line, then (one-based position, shaft x, head y) on view 164 at 50%.
POINTS = {
    1: [(10, 3021, 459), (26, 3727, 459), (33, 4047, 457)],
    2: [(18, 3492, 545), (30, 4051, 531)],
    3: [(5, 2721, 627), (24, 3663, 635), (29, 3879, 615)],
    4: [(14, 3280, 714), (29, 3985, 691)],
    5: [(9, 2943, 814), (13, 3139, 805)],
    6: [(8, 2900, 907), (15, 3215, 901), (23, 3560, 887)],
    7: [(8, 2899, 997), (19, 3428, 979)],
    8: [(18, 3401, 1074), (32, 4048, 1041)],
    9: [(7, 2867, 1193), (23, 3667, 1155), (24, 3717, 1149), (31, 3981, 1127)],
    10: [(8, 2923, 1274), (18, 3409, 1255)],
    11: [(2, 2619, 1379), (8, 2952, 1365), (14, 3340, 1350)],
    12: [(17, 3428, 1437)],
    13: [(14, 3192, 1537), (22, 3578, 1516), (29, 3975, 1497)],
    14: [(4, 2692, 1651), (27, 3983, 1599)],
    15: [(23, 3785, 1700)],
    16: [(5, 2738, 1818), (9, 2935, 1817), (28, 3876, 1785)],
    17: [(9, 2915, 1898), (14, 3165, 1900)],
    18: [(5, 2786, 1995), (25, 3839, 1960)],
    20: [(1, 2524, 2197)],
    21: [(27, 3795, 2227), (31, 3985, 2226)],
    22: [(26, 3729, 2329), (31, 4008, 2302)],
    23: [(15, 3317, 2443)],
    24: [(3, 2607, 2562), (26, 3819, 2511)],
    25: [(11, 3001, 2645), (20, 3447, 2626), (21, 3504, 2626)],
    26: [(19, 3483, 2722)],
}


def offset(page, x, y, cutoff):
    def edge(start):
        rows = []
        for j in range(y+start, y+start+9):
            for i in range(x+7, x-36, -1):
                if page.getpixel((i,j)) < cutoff:
                    rows.append(i)
                    break
        return round(median(rows)) if rows else None
    upper, lower = edge(14), edge(44)
    return None if upper is None or lower is None else upper - lower


def main(folder):
    with (HERE / "lines.tsv").open() as source:
        lines = {int(r["line"]): r["signs"].split()
                 for r in csv.DictReader(source, delimiter="\t")}
    sites = {(n,k): (x,y) for n,row in POINTS.items() for k,x,y in row}
    assert set(sites) == {(n,k) for n,row in lines.items()
                          for k,s in enumerate(row,1) if s in ("q","9")}
    earlier = (HERE.parent / "f158/read1.txt").read_text().splitlines()
    row = next(r.split()[1:] for r in earlier if r.startswith("L15:"))
    assert row[-10:-3] == lines[15][18:25] == "X P r W 9 n 4".split()
    page = Image.open(folder / "164.jpg").convert("L")
    assert page.size == (4397,3446)
    sheet = Image.new("L", (850,900), 255)
    draw = ImageDraw.Draw(sheet)
    print("site sign 195 200 205 210")
    for i, ((n,k),(x,y)) in enumerate(sites.items()):
        label = f"{n}.{k} {lines[n][k-1]}"
        print(label, *(offset(page,x,y,t) for t in (195,200,205,210)))
        a,b = i%10*85, i//10*150
        sheet.paste(page.crop((x-33,y-8,x+22,y+82)).resize((82,132)), (a,b))
        draw.text((a,b+133),label,fill=0)
    sheet.save(folder / "vouldra.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]))

"""Compare selected view 71 runs against the previous Paris proposals."""
from pathlib import Path
import sys

from concordance import reconcile, windows
from kernels import LOCAL
from parallels import NEW

HERE = Path(__file__).parent
# Selected runs, right to left. R1 and R2 are separated by ordinary waw.
# S2 starts at the right margin. S2b starts after ordinary Arabic.
RUNS = """
R1 225 wedge780 scoop732 pole674 longloop625 slash586 flag554
R2 225 wedge466 flag428 em369 box318 curl265 arch236
S1 198 flag262 pair211 curl165 angular114
S2 378 longloop1386 pair1335 box1267 pair1206 crook1163 flag1111 triangle1050 fork992
S2b 333 pair758 flag702 brush656 tail600 box548 curl491 eyed432 oval372 teeth317 tee277 drop233 pair181 arch143 box96
S3 487 plus1386 flag1336 three1266 wave1212 jay1148
"""
TRIAL = {("R1", 4): "ر", ("R1", 5): "ا", ("R2", 3): "ج",
         ("S1", 4): "خ", ("S2", 1): "ر", ("S2b", 2): "ق", ("S3", 5): "ر"}


def compare():
    bands, old = reconcile()
    assert old == (HERE / "concordance.tsv").read_text(encoding="utf8")
    lines = ["run\tindex\tx\ty\tshape\tparallels_key\ttrial"]
    words, points = {}, []
    for line in RUNS.strip().splitlines():
        run, y, *tokens = line.split()
        prev = 1500
        words[run] = ""
        for i, token in enumerate(tokens, 1):
            name = token.rstrip("0123456789")
            x = int(token[len(name):])
            assert 0 < x < prev
            prev = x
            prior = NEW.get(name, "?")
            trial = TRIAL.get((run, i), prior)
            words[run] += trial
            points.append((run, i, x, int(y)))
            lines.append(f"{run}\t{i}\t{x}\t{y}\t{name}\t{prior}\t{trial}")
    print(words)
    assert words["R1"] + "و" + words["R2"] == "زعفرانوزنجبيل"
    assert words["S1"] + words["S2"][:3] == "نويخروب"
    assert words["S2b"][1:7] == "قشربيض"
    assert words["S2b"][-3:] + words["S3"] == "ولباندكر"
    for target in ("نويخروب", "نويسرو", "قشربيض", "ولباندكر", "زعفران", "زنجبيل"):
        scores = []
        for (b, i), rows in windows(bands, len(target)):
            value = "".join(LOCAL.get((b, i+j), row[3]) for j, row in enumerate(rows))
            scores.append((sum(a == c for a, c in zip(target, value)), b, i, value))
        scores.sort(reverse=True)
        print(target, len(scores), scores[:3])
        if target == "نويخروب":
            assert scores[0] == (6, "A1", 19, "نويسروب") and scores[1][0] == 3
    return "\n".join(lines) + "\n", points


def sheet(folder, points):
    from PIL import Image, ImageDraw
    sheet = Image.new("RGB", (1520, 1640), "white")
    draw = ImageDraw.Draw(sheet)
    top = 0
    for stem, box in [("got67", (791, 1017, 1645, 1220)), ("got79", (746, 445, 1668, 655)),
                      ("A", (0, 149, 531, 357)), ("R", (0, 80, 900, 323)),
                      ("S", (0, 115, 1500, 550)), ("K", (280, 28, 1280, 220))]:
        draw.text((10, top), stem, fill="black")
        top += 20
        with Image.open(folder / (stem + ".jpg")) as im:
            sheet.paste(im.crop(box), (10, top))
        for run, i, x, y in points:
            if run[0] == stem:
                draw.text((x+10, top+y-box[1]+40), str(i), anchor="mt", fill="red")
        top += box[3] - box[1]
    assert top <= sheet.height
    sheet.save(folder / "seeds.png")


if __name__ == "__main__":
    table, points = compare()
    assert table == (HERE / "seeds.tsv").read_text(encoding="utf8")
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]), points)

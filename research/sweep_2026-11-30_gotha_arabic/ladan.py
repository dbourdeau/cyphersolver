"""Compare view 24 with the earlier ingredient lists. Optional local image sheet."""
from pathlib import Path
import sys

from parallels import NEW
from resins import data

# Q1 excludes the opening Arabic لادن. Q2 excludes the preceding يابس.
ROWS = {
    "Q1": (126, "pair545 drop494 curl453 scoop400 fork347 pair292 pair247 pin217 flag173 plus138 loopcomb97"),
    "Q2": (244, "pair1304 eye1262 flag1214 three1160 arch1124 pair1075 wave1019 two945 three909 pin876"),
}
LOCAL = {("H1", 1): "لا", ("Q1", 9): "ق", ("Q1", 11): "س"}


def comparison():
    prior = {(band, i): name for band, i, x, y, name in data()}
    table = ["band\tindex\tx\ty\tshape\tcommon\tlocal\treading"]
    output = {}
    for band, (y, series) in ROWS.items():
        out = []
        for i, token in enumerate(series.split(), 1):
            name = token.rstrip("0123456789")
            x = int(token[len(name):])
            prior[band, i] = name
            common = NEW.get(name, "?")
            local = LOCAL.get((band, i), ".")
            read = common if local == "." else local
            out.append(read)
            table.append(f"{band}\t{i}\t{x}\t{y}\t{name}\t{common}\t{local}\t{read}")
        output[band] = "".join(out)

    def run(band, first, last):
        return [prior[band, i] for i in range(first, last+1)]

    assert run("Q1", 1, 6) == run("H1", 4, 9)
    assert run("Q1", 2, 6) == run("E1", 1, 5)
    assert run("Q2", 6, 9) == run("D1", 1, 4)
    assert run("Q2", 10, 10) == ["pin"] and run("D1", 5, 5) == ["bow"]
    assert run("Q2", 2, 5) == ["eye", "flag", "three", "arch"]
    assert run("E4", 5, 8) == ["eye", "cross", "three", "staff"]
    assert prior["H1", 1] == "x"
    h = LOCAL["H1", 1] + "".join(NEW[s] for s in run("H1", 2, 9))
    assert h == "لادن" + output["Q1"][:6]
    assert output == {"Q1": "وميعهوورقاس", "Q2": "وصندلوكندر"}
    return "\n".join(table) + "\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    panel = Image.new("RGB", (1500, 750), "white")
    draw = ImageDraw.Draw(panel)
    for ref, height, box, left, top, caption in [
        ("Q", 591, (0, 45, 1500, 320), 0, 25, "Q1 and Q2  /  view 24"),
        ("H", 453, (1000, 156, 1500, 350), 10, 335, "H1  /  view 46"),
        ("E", 697, (0, 83, 407, 277), 555, 335, "E1  /  view 72"),
        ("E", 697, (1010, 565, 1350, 697), 1000, 335, "E4  /  view 72"),
        ("D", 455, (980, 182, 1310, 371), 10, 550, "D1  /  view 62"),
        ("Q", 591, (790, 155, 1450, 321), 385, 550, "Q2  /  view 24"),
    ]:
        with Image.open(folder / (ref+".jpg")) as im:
            assert im.size == (1500, height)
            panel.paste(im.crop(box), (left, top))
        draw.text((left, top-19), caption, fill="black")
    for line in comparison().splitlines()[1:]:
        band, i, x, *_ = line.split("\t")
        y = 32 if band == "Q1" else 175
        draw.text((int(x)-4, y), i, fill="red")
        draw.line((int(x), y+12, int(x), y+23), fill="red")
    panel.save(folder / "ladan.png")


if __name__ == "__main__":
    print(comparison(), end="")
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))

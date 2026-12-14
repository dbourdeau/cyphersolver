"""Check Paris views 47 and 73 against the earlier transcriptions."""
from pathlib import Path
import sys

import parallels
import resins

# View, IIIF region and returned height at width 1500.
CROPS = {"J": (47, "2390,1850,1700,850", 750),
         "F": (73, "2440,510,1660,810", 732)}
BANDS = {
    "J1": (380, "flag1335 brush1280 plus1235 three1193 pin1150"),
    "F1": (414, "scoop642 foot590 drop526 plus490 three449 drop401 curl352 pair307 wave237 flag181 ring119"),
}


def rows():
    for band, (y, items) in BANDS.items():
        for i, item in enumerate(items.split(), 1):
            name = item.rstrip("0123456789")
            yield band, i, int(item[len(name):]), y, name


def replay():
    old = {(b, i): s for b, i, _, _, s in (*parallels.rows(), *resins.data())}
    names = {(b, i): s for b, i, _, _, s in rows()}
    # The initial pair is identical in the old transcription of K1,
    # where the old contextual proposal changes the first letter to qaf.
    for i in (1, 2):
        assert names["J1", i] == old["K1", i]
    assert parallels.LOCAL["K1", 1] == "ق"
    assert names["J1", 5] == old["K1", 3] == old["K2", 3]
    for i in (6, 7):
        assert names["F1", i] == old["H1", i-1]
    assert names["F1", 2] not in parallels.NEW
    lines = ["band\tindex\tx\ty\tshape\tprior\tcommon\tlocal\ttrial"]
    trial = {"F1": "", "J1": ""}
    for b, i, x, y, s in rows():
        prior = parallels.PRIOR.get(s, "?")
        common = parallels.NEW.get(s, "?")
        local = "ظ" if (b, i) == ("F1", 2) else "."
        letter = common if local == "." else local
        trial[b] += letter
        lines.append(f"{b}\t{i}\t{x}\t{y}\t{s}\t{prior}\t{common}\t{local}\t{letter}")
    assert trial == {"J1": "نشادر", "F1": "عظمادميوكن?"}
    return "\n".join(lines) + "\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    panel = Image.new("RGB", (1230, 852), "white")
    draw = ImageDraw.Draw(panel)
    for tag, box, u, v, label in [
        ("J", (883, 180, 1488, 479), 5, 29, "J1  /  view 47"),
        ("K", (892, 42, 1288, 235), 645, 29, "K1  /  view 33"),
        ("F", (34, 309, 842, 536), 5, 381, "F1  /  view 73"),
        ("H", (1040, 158, 1445, 346), 5, 646, "H1  /  view 46"),
        ("P", (727, 260, 1099, 427), 840, 381, "P2  /  view 22"),
    ]:
        _, _, height = {**CROPS, **parallels.CROPS, **resins.CROPS}[tag]
        with Image.open(folder / (tag+".jpg")) as im:
            assert im.size == (1500, height)
            panel.paste(im.crop(box), (u, v))
        draw.text((u, v-21), label, fill="black")
        if tag in CROPS:
            for b, i, x, y, _ in rows():
                if b[0] == tag:
                    a, h = u+x-box[0], v+y-box[1]
                    draw.text((a-5, h-69), str(i), fill="red")
                    draw.line((a, h-54, a, h-40), fill="red")
    panel.save(folder / "nushadir.png")


if __name__ == "__main__":
    print(replay(), end="")
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))

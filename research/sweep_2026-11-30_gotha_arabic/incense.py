"""Paris Arabe 2764. Replay three ingredient-list trials, optionally with local crops."""
from pathlib import Path
import sys

# Gallica image, native region, delivered height at width 1500.
SOURCES = {
    "A": (67, "2520,1290,1550,640", 619),
    "B": (67, "2520,2250,1550,650", 629),
    "C": (69, "2430,2930,1850,392", 318),
}
# y is the middle of the cipher band. x positions are approximate centres.
# A single / marks a gap of plain writing. Unknown shapes retain descriptive IDs.
BANDS = """
A1 278 teeth1450 pair1400 three1350 pair1300 humps1250 eye1190 plus1135 arch1090 box1025 plus975 flag925 / wave790 stem717 drop660 bow615 curl569 drop508 pair448 jay388 pair340 curl280 comb220 bow174 pair122 box78
A2 400 pair1460 loop1410 curl1365 teeth1326 hook1275 curl1228 flag1166
B1 189 jay267 pair210 curl148
B2 306 pair1465 bolt1410 eye1360 plus1316 arch1275 box1216 plus1175 flag1116 three1054 wave985 bow921 pair854 bolt798 jay739 plus686 rake626 bow576 curl528 / bolt73
B3 422 loop1457 plus1395 bow1348 plus1295 staff1252 star1205 box1135
C1 86 flag1228 pair1186 curl1140 arch1096 box1047 hook997 pair947 comb906 flag858 three813 tail758 pair719 comb676 twin626 blot580 flag542 arch506 plus464 wedge421 bent375 rake330 pair281 bolt241
C2 185 eye1452 plus1416 arch1388 box1350 plus1327 flag1289 three1252 wave1199 tail1140
"""

# Working assignments only. A close match in shape need not imply a shared value.
BASE = dict(plus="ا", arch="ل", box="ب", flag="ن", pair="و", three="د",
            wave="ك", bow="ر", teeth="ع", comb="س")
TRIAL = dict(BASE, tail="ر", bolt="ح", eye="ص")


def rows():
    for row in BANDS.strip().splitlines():
        ref, y, *tokens = row.split()
        previous = 1500
        for i, t in enumerate((t for t in tokens if t != "/"), 1):
            name = t.rstrip("0123456789")
            x = int(t[len(name):])
            assert 0 < x < previous, t
            previous = x
            yield ref, i, x, int(y), name


def replay():
    lines = ["band\tindex\tx\ty\tsign\tbase\ttrial"]
    bands = {}
    for ref, i, x, y, s in rows():
        bands.setdefault(ref, []).append(s)
        lines.append(f"{ref}\t{i}\t{x}\t{y}\t{s}\t{BASE.get(s,'?')}\t{TRIAL.get(s,'?')}")
    for ref, signs in bands.items():
        print(ref, *("".join(key.get(s, "?") for s in signs) for key in (BASE, TRIAL)))
    def hits(word, key):
        return [(ref, i+1) for ref, signs in bands.items()
                for i in range(len(signs))
                if "".join(key.get(s, "?") for s in signs[i:i+len(word)]) == word]
    assert hits("لبان", BASE) == [("A1", 8), ("B2", 5), ("C2", 3)]
    assert hits("عود", BASE) == [("A1", 1)]
    assert hits("لباندكر", BASE) == [("B2", 5)]
    assert hits("لباندكر", TRIAL) == [("B2", 5), ("C2", 3)]
    assert not hits("سندروس", BASE)
    assert hits("سندروس", TRIAL) == [("C1", 8)]
    stretch = bands["C1"][-2:] + bands["C2"]
    assert stretch[:-1] == bands["B2"][:10]
    assert "".join(TRIAL[s] for s in stretch) == "وحصالباندكر"
    return "\n".join(lines)+"\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    page = Image.new("RGB", (1500, 1750), "white")
    draw = ImageDraw.Draw(page)
    top = 0
    for label, (view, region, height) in SOURCES.items():
        src = folder / (label+".jpg")
        im = Image.open(src)
        if im.size != (1500, height):
            raise ValueError(f"Check {src} dimensions")
        draw.text((10, top), f"{label}   BnF Arabe 2764, Gallica {view}, {region}", fill="black")
        top += 20
        page.paste(im, (0, top))
        for ref, i, x, y, sign in rows():
            if ref[0] == label:
                draw.text((x-6, top+y+40), str(i), fill="red")
        top += height+15
    page.save(folder/"incense.png")


if __name__ == "__main__":
    result = replay()
    table = Path(__file__).with_suffix(".tsv")
    if sys.argv[1:] == ["--write"]:
        table.write_text(result, encoding="utf8")
    else:
        assert table.read_text(encoding="utf8") == result
        if len(sys.argv) == 2:
            sheet(Path(sys.argv[1]))

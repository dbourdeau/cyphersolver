"""Compare short strings in Gallica views 22, 33 and 44 with the earlier lists."""
from pathlib import Path
import sys

import incense
import resins

CROPS = {
    "K": (33, "2560,2160,1650,1160", 1055),
    "L": (44, "800,2650,1610,445", 415),
    "P": (22, "805,1300,1660,640", 578),
}

# Position after each mnemonic is the approximate x centre. Read right to left.
BANDS = """
K1 128 flag1192 brush1139 pin1086 box1035 curl988 eyed944 flag881 scoop830 plus780 drop739 pair685 drop642 rake597 arch559 pair518 arch476 box429 plus381 flag340
K2 677 brush705 scoop648 pin598 plus557 comb507 three451 pair406 brush362 scoop299 pin239 bolt184 flag130
K3 791 wedge1460 curl1420 pin1379 pair1328 arch1287 box1230 plus1174 flag1130 three1078 wave1011 pin951
L1 101 brush730 bolt674 drop623 bolt570 flag525 wedge478 curl434 pin386 pair348 three302 drop256 scoop201 box139 three97 plus55
L2 225 comb1418 pair1368 three1322
P1 212 box1049 wedge984 fork919 pin867 wave809 tee751 plus704 flag657 / brush571 scoop506 pin459 flag401 crook339 plus303 comb254 pair204 three157
P2 337 brush1360 plus1309 drop1244 / scoop1044 eye967 pole911 pair862 pin815
"""

# Compare a literal reuse of the old global values with a new common trial.
# 'scoop' has no global value in resins. The new trial generalizes its ayn.
PRIOR = {**incense.TRIAL, **resins.EXTRA}
NEW = dict(PRIOR, brush="ش", scoop="ع", eyed="ض", tee="ت", pole="ف", crook="ط")
LOCAL = {("K1", 1): "ق", ("K2", 11): "خ", ("L1", 4): "خ", ("P1", 12): "ق"}


def rows():
    for line in BANDS.strip().splitlines():
        ref, y, *tokens = line.split()
        prev = 1500
        i = 0
        for token in tokens:
            if token == "/":
                continue
            name = token.rstrip("0123456789")
            x = int(token[len(name):])
            i += 1
            assert 0 < x < prev and 0 < int(y) < CROPS[ref[0]][2]
            prev = x
            yield ref, i, x, int(y), name


def replay():
    lines = ["row\tindex\tx\ty\tshape\tprior\tcommon\tlocal\ttrial"]
    signs = {}
    trials = {}
    changes = {}
    for ref, i, x, y, name in rows():
        prior = PRIOR.get(name, "?")
        common = NEW[name]
        local = LOCAL.get((ref, i), ".")
        value = common if local == "." else local
        if local != ".":
            assert value != common
            changes[ref, i] = value
        lines.append(f"{ref}\t{i}\t{x}\t{y}\t{name}\t{prior}\t{common}\t{local}\t{value}")
        signs.setdefault(ref, []).append(name)
        trials[ref] = trials.get(ref, "") + value
    assert changes == LOCAL
    for ref, s in trials.items():
        print(ref, s)
    # Compare the shapes first, including matches across physical lines.
    assert signs["K2"][:3] == signs["K2"][7:10] == signs["P1"][8:11]
    assert signs["K2"][-2:] + signs["K3"][:3] == signs["L1"][3:8]
    assert signs["L1"][-1:] + signs["L2"] == signs["P1"][-4:]
    assert signs["K1"][-4:] == signs["K3"][4:8]
    earlier = {}
    for ref, _, _, _, shape in resins.data():
        earlier.setdefault(ref, []).append(shape)
    assert signs["K1"][11:14] == earlier["I1"][1:4]
    assert signs["K2"][3:6] == earlier["E4"][-3:]
    assert signs["K3"][-3:] == earlier["H1"][-3:]
    assert trials["K2"] + trials["K3"] == "شعراسدوشعرخنزيرولباندكر"
    assert trials["L1"] + trials["L2"] == "شحمخنزيرودمعبداسود"
    for name in ("flag", "bolt"):
        hits = [(ref, i, trials[ref][i-1]) for ref, i, _, _, t in rows() if t == name]
        print(name, hits)
        assert len({v for _, _, v in hits}) == 2
    return "\n".join(lines)+"\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    page = Image.new("RGB", (1500, sum(h+60 for _, _, h in CROPS.values())), "white")
    draw = ImageDraw.Draw(page)
    top = 0
    for label, (view, region, height) in CROPS.items():
        im = Image.open(folder / (label+".jpg"))
        if im.size != (1500, height):
            raise ValueError(label)
        draw.text((10, top), f"{label}   BnF Arabe 2764, Gallica {view}, {region}", fill="black")
        top += 25
        page.paste(im, (0, top))
        for ref, i, x, y, name in rows():
            if ref[0] == label:
                draw.text((x-6, top+y+40), str(i), fill="red")
        top += height+35
    page.save(folder / "parallels.png")


if __name__ == "__main__":
    result = replay()
    path = Path(__file__).with_suffix(".tsv")
    if sys.argv[1:] == ["--write"]:
        path.write_text(result, encoding="utf8")
    else:
        assert result == path.read_text(encoding="utf8")
        if len(sys.argv) == 2:
            sheet(Path(sys.argv[1]))

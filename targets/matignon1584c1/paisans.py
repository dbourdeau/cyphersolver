"""Test the number crossing R19/20 and the qualifications to the request."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1500, 1040), 255)
    pen = ImageDraw.Draw(out)
    with Image.open(folder / "r151.jpg") as im:
        out.paste(im.crop((435, 1742, 1935, 2029)))
    with Image.open(folder / "rlow.jpg") as im:
        out.paste(im.crop((435, 64, 1935, 250)), (0, 287))
    for j, (site, name, x, y) in enumerate([
        ("R19.39", "dit7230", 825, 231), ("R20.3", "dit5730", 265, 385),
        ("R33.40", "rlow", 1771, 891), ("R19 end", "dit7230", 1252, 227),
        ("R20.4-5", "dit5730", 380, 385), ("R20.35", "dit7230", 919, 383),
        ("R21.11", "dit5730", 822, 520), ("R22.26", "rlow", 1260, 116),
        ("R23.5", "rlow", 675, 187),
    ]):
        u, v = 500*(j % 3), 477+184*(j//3)
        pen.text((u+5, v+73), site, fill=0)
        with Image.open(folder / (name+".jpg")) as im:
            if name == "rlow":
                block = im.crop((x-85, y-40, x+124, y+40)).resize((418, 160))
            else:
                block = im.crop((x-170, y-80, x+248, y+80))
            out.paste(block, (u+78, v))
        pen.line((u+248, v+160, u+248, v+172), fill=0)
    out.save(folder / "paisans.png")


def main():
    k = table(ROOT / "key.tsv")
    alt = table(ROOT / "contributor_tydverk/key.tsv")
    rows = {i: record(ROOT / "texts/transcription.txt", f"R{i}:") for i in [19, 20, 21, 22, 23, 33]}
    first = ROOT / "texts/r_pass1.txt"
    second = ROOT / "texts/r_pass2.txt"
    assert record(second, "R19:")[-9:] == "y 3 4 M R e 3h 3 c".split()
    assert record(first, "R20:")[3:10] == "P ± 7 oo 4 n W".split()
    assert record(first, "R21:")[-15:] == "e M W X f c e th + tt 6 e D 7 oo".split()
    assert record(second, "R22:")[19:25] == "7 e X dx e 6".split()
    assert record(second, "R22:")[3:6] == ["6", "e", "6^"]
    a = alt["DBL"]
    edits = {
        19: {39: "q", 46: "u", 48: ""},
        20: {3: "[q]", 4: "p", 5: a, 11: "qui", 17: "i", 29: a, 33: "[e]", 35: alt["P4"]},
        21: {9: alt["P4"], 10: "[e]", 11: "[n]", 25: "m", 27: "e", 34: "", 38: "m"},
        22: {2: "qui", 4: "m", 6: "", 7: "", 8: "", 16: "n", 26: "ss", 28: "", 33: "par", 45: "x"},
        23: {5: "m", 9: "[e]", 19: "n"}, 33: {40: "q"},
    }

    def span(r, a, b):
        ts = rows[r][a-1:b]
        new = "".join(edits[r].get(i, k.get(t, "?")) for i, t in enumerate(ts, a))
        print(r, a, b, " ".join(ts), "->", new)
        return new

    assert span(19, 39, 44) == span(33, 40, 45) == "quatre"
    assert span(19, 31, 48) + span(20, 1, 10) == "ruynerquequatreoucin[q]paisans"
    assert span(20, 11, 39) == "quilnyfailoictauoirtantd[e]sguart"
    assert span(21, 1, 28) == "auprisdug[e][n]araldeceroyaumeet"
    assert span(21, 29, 42) + span(22, 1, 14) == "surceleroyhlmedistquilmeprioit"
    assert span(22, 15, 47) + span(23, 1, 16) == "quencoresqueieusseplusparticulieretexprescomand[e]mentduleroy"
    assert span(23, 17, 42) == "ienentreprinceriencontrele"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

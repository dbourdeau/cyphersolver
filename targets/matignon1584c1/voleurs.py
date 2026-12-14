"""Compare every filed Pr and the clauses around voleurs and volonte."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table

SITES = [
    ("R01", 3, 578, 674), ("R12", 1, 524, 1351),
    ("R18", 12, 864, 1796), ("R18", 20, 1160, 1796),
    ("V03", 20, 1445, 818), ("V12", 23, 1511, 1440),
    ("V19", 11, 1220, 1922), ("H3", 35, 1320, 911),
    ("H4", 37, 1370, 984),
]


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1500, 840), 255)
    pen = ImageDraw.Draw(out)
    for j, (r, i, x, y) in enumerate(SITES):
        u, v = 500*(j % 3), 115*(j//3)
        name = {"R": "r151", "V": "v151", "H": "h152"}[r[0]]
        pen.text((u+6, v+49), f"{r}.{i}", fill=0)
        with Image.open(folder / (name+".jpg")) as im:
            out.paste(im.crop((x-185, y-52, x+235, y+51)), (u+65, v))
        pen.line((u+250, v+103, u+250, v+112), fill=0)
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((719, 1307, 2219, 1490)), (0, 350))
        out.paste(im.crop((1430, 1320, 1730, 1410)), (0, 747))
        out.paste(im.crop((785, 1810, 1085, 1900)), (360, 747))
    with Image.open(folder / "h152.jpg") as im:
        out.paste(im.crop((140, 814, 1640, 1018)), (0, 539))
    with Image.open(folder / "r151.jpg") as im:
        out.paste(im.crop((700, 1475, 1000, 1565)), (720, 747))
    with Image.open(folder / "h152.jpg") as im:
        out.paste(im.crop((875, 920, 1175, 1010)), (1080, 747))
    out.save(folder / "voleurs.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {s.split(":")[0]: s.split()[1:] for s in (ROOT / "texts/transcription.txt").read_text().splitlines()
            if s.startswith(("R", "V", "H")) and ":" in s}
    hits = [(r, i) for r, ts in rows.items() for i, t in enumerate(ts, 1) if t == "Pr"]
    assert hits == [(r, i) for r, i, x, y in SITES]
    for r, i in hits:
        print(r, i, " ".join(rows[r][max(0, i-5):i+4]))
    assert record(ROOT / "retest_C/v_pass1.txt", "V12:")[34] == "c"
    assert record(ROOT / "retest_C/v_pass2.txt", "V11:")[24] == "ft"
    assert record(kv / "transcription_f152r.txt", "f152r_L03")[-1] == "IF"
    assert record(ROOT / "texts/r_pass2.txt", "R12:")[20] == "g3"
    edits = {
        "R11": {}, "R12": {1: "par", 6: "[g]", 11: "n", 17: "m", 21: "z", 32: "m", 36: "par"},
        "V03": {20: "[par]"},
        "R18": {18: "par", 20: "l"}, "V19": {11: "l", 14: alt["P4"]},
        "V11": {23: "m", 25: "ss", 26: "[e]", 29: "[e]", 34: "qui"},
        "V12": {23: "l", 35: "c", 37: "m"},
        "H3": {12: "d", 19: alt["SLH"], 23: alt["DBL"], 28: "[u]", 35: "l"},
        "H4": {5: "r", 13: "[q]", 21: alt["DBL"], 26: "[ss]", 31: "qui", 37: "l"},
    }

    def span(r, a, b):
        ts = rows[r][a-1:b]
        literal = "".join(k.get(t, "?") for t in ts)
        new = "".join(edits[r].get(i, k.get(t, "?")) for i, t in enumerate(ts, a))
        print(r, a, b, literal, "->", new)
        return new

    assert span("R11", len(rows["R11"])-5, len(rows["R11"])) + span("R12", 1, 2) == "lapluspart"
    assert span("R12", 3, 42) == "des[g]ensonttresmarizdontaucunsmontparleetdi"
    assert span("V03", 14, 22) == "faictz[par]la"
    assert span("R18", 18, 21) == "parole"
    assert span("V19", 9, 17) == "telesgens"
    assert span("V11", 21, 37) == "etmass[e]ur[e]oresquille"
    assert span("V12", 7, 44) == "lesuportdetelzuoleursilseroictmalsuyuy"
    assert span("H3", 12, 43) == "debayonnequeiaytro[u]ezenuolontedeso"
    assert span("H4", 1, 20) == "posersiieuoy[q]cesoict"
    assert span("H4", 21, 43) == "abone[ss]ientquiyueuilefaire"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

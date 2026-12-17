"""Compare the two forks on R10 and replay the warning from R08 to R11."""
from itertools import product
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1500, 704), 255)
    draw = ImageDraw.Draw(out)
    with Image.open(folder / "r151.jpg") as im:
        out.paste(im.crop((435, 1044, 1935, 1370)))
        for j, (label, x, y) in enumerate([
            ("R10.5-6", 634, 1231), ("R10.9", 727, 1231), ("R09.7", 738, 1164),
            ("R09.38", 1641, 1168), ("R10.35", 1580, 1233), ("R10.38", 1665, 1233),
            ("R11.3", 566, 1294), ("R11.35", 1507, 1290), ("R08.33", 1391, 1093),
        ]):
            u, v = 500*(j % 3), 333+123*(j//3)
            draw.text((u+3, v+51), label, fill=0)
            out.paste(im.crop((x-180, y-55, x+236, y+52)), (u+77, v))
            draw.line((u+257, v+108, u+257, v+117), fill=0)
    out.save(folder / "ozeront.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {r: record(ROOT / "texts/transcription.txt", r+":") for r in ("R08", "R09", "R10", "R11")}
    p2 = ROOT / "texts/r_pass2.txt"
    assert record(p2, "R09:")[:9] == "Dp 4 oo 6 e M R e c".split()
    assert record(p2, "R10:")[2:11] == "6^ f 4 4 X e R 7 e".split()
    assert record(kv / "transcription.txt", "f151_L08")[31:37] == "CG DBL IF D7 HSH CG".split()
    edits = {
        "R08": {33: alt["CG"], 34: alt["DBL"], 39: "n"},
        "R09": {3: "[s]", 4: "m", 7: "r", 9: "", 25: "ss", 26: k["L"],
                28: alt["DBL"], 29: k["w"], 38: "[?]"},
        "R10": {1: "[e]", 6: alt["P4"], 9: k["R"], 21: "n", 24: alt["DBL"], 35: alt["QC"]},
        "R11": {3: "n", 13: "n", 35: "n", 36: alt["P4"]},
    }

    def span(r, a, b):
        ts = rows[r][a-1:b]
        new = "".join(edits[r].get(i, k.get(t, "?")) for i, t in enumerate(ts, a))
        print(r, a, b, "".join(k[t] for t in ts), "->", new)
        return new

    for a, b, c in product(("C4", "P4"), ("C4", "P4"), ("6^", "R")):
        edits["R10"].update({5: alt[a], 6: alt[b], 9: k[c]})
        print(a, b, c, end=" ")
        span("R10", 3, 11)
    edits["R10"].update({5: alt["C4"], 6: alt["P4"], 9: k["R"]})
    assert span("R08", 33, 48) == "carilznetaschent"
    assert span("R09", 1, 22) == "quea[s]metrecesteprouince"
    assert span("R09", 23, 45) == "aussimaloupisquele[?]ettoute"
    assert span("R10", 1, 11) == "[e]npraguerie"
    assert span("R10", 12, 46) == "etsesententtantsuportezqueenfinilzoze"
    assert span("R11", 1, 28) == "rontentreprendretouteschoses"
    assert span("R11", 29, 46) == "ierecongnoyquelaplus"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

"""Check the opening against the other Q label and the two later Cale groups."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1500, 867), 255)
    draw = ImageDraw.Draw(out)
    with Image.open(folder / "r151.jpg") as im:
        out.paste(im.crop((432, 590, 1932, 903)))
    with Image.open(folder / "op-high.jpg") as im:
        assert im.size == (1500, 561)
        out.paste(im.crop((0, 92, 1500, 454)), (0, 313))
    for j, (label, src, x, y) in enumerate([
        ("R02.36", "r151", 1395, 725), ("H5.25", "h152", 960, 1024),
        ("R09.25", "r151", 1245, 1176), ("R18.5", "r151", 650, 1796),
        ("R24.1", "rlow", 545, 266), ("R03.36", "r151", 1410, 783),
    ]):
        u, v = 500*(j % 3), 676+95*(j//3)
        draw.text((u+3, v+37), label, fill=0)
        with Image.open(folder / (src + ".jpg")) as im:
            out.paste(im.crop((x-180, y-40, x+241, y+45)), (u+69, v))
        draw.line((u+249, v+85, u+249, v+93), fill=0)
    out.save(folder / "casse.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {s.split(":")[0]: s.split()[1:] for s in (ROOT / "texts/transcription.txt").read_text().splitlines()
            if s.startswith(("R", "V", "H")) and ":" in s}
    assert [(r, i) for r, ts in rows.items() for i, t in enumerate(ts, 1)
            if t == "Q"] == [("R02", 36), ("H5", 25)]
    assert rows["R18"][2:6] == rows["R23"][-2:] + rows["R24"][:2] == ["c", "4", "tt", "e"]
    second = ROOT / "texts/r_pass2.txt"
    assert record(second, "R02:")[29:35] == ["T", "3", "c", "A", "Q", "e"]
    assert record(second, "R03:")[19:22] == ["e", "c", "3h"]
    assert record(second, "R03:")[32:36] == ["3", "4", "zz", "M"]
    assert record(kv / "transcription.txt", "f151_L02")[12:16] == ["Q9", "HSH", "C3", "DOT3"]
    edits = {
        "R01": {17: alt["P4"], 18: "qui", 30: "d", 38: "d", 42: "r",
                49: "[n]", 50: "[g]"},
        "R02": {2: "s", 3: "", 13: "que", 22: "", 23: alt["DBL"], 29: "n",
                33: "", 36: "ss", 48: "l", 53: "qui"},
        "R03": {5: "n", 7: "n", 21: "", 34: "[qui]", 36: "par",
                43: "[Mr]", 46: "", 48: alt["DBL"]},
        "R04": {21: "x", 36: alt["P4"], 40: "[n]", 47: "n", 49: ""},
    }

    def span(r, a, b):
        ts = rows[r][a-1:b]
        new = "".join(edits.get(r, {}).get(i, k.get(t, "?")) for i, t in enumerate(ts, a))
        print(r, a, b, "".join(k.get(t, "?") for t in ts), "->", new)
        return new

    assert span("H5", 22, 26) == "soubz"
    assert span("R18", 3, 6) == span("R23", 43, 44) + span("R24", 1, 2) == "cale"
    assert span("R01", 4, 53) == "ilestdefesoingquilplaiseauleroydeconsidererqueleslo[n][g]ueu"
    assert span("R02", 1, 30) == "rsetremisesquelonfaictalaruyne"
    assert span("R02", 31, 53) == "ducasseetautresuoleursqui"
    assert span("R03", 1, 33) == "tiennentlechasteaudecomiacenquercy"
    assert span("R03", 34, 52) + span("R04", 1, 6) == "[qui]apartienta[Mr]desaintsuplice"
    assert span("R04", 7, 54) == "etautreslieulxetfortzderouergue[n]etendentqueamal"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

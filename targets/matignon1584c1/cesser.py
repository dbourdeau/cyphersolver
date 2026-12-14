"""Check the diamond with a cross below it in the Comiac correspondence."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table

# Filed positions. Include two counterexamples with different shapes.
MARKS = {
    "V24": (11, "v151", 1163, 2284),
    "V25": (3, "v151", 844, 2345),
    "H7": (21, "h152", 845, 1172),
    "V18": (3, "v151", 871, 1865),
    "R30": (33, "rlow", 1441, 669),
    "R09": (25, "r151", 1245, 1176),
    "R14": (12, "r151", 832, 1526),
    "R26": (33, "rlow", 1628, 392),
    "R31": (4, "rlow", 652, 730),
}


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1460, 810), 255)
    pen = ImageDraw.Draw(out)
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((743, 2157, 2203, 2470)))
    for j, (r, (i, name, x, y)) in enumerate(MARKS.items()):
        left, top = 485*(j % 3), 335+120*(j//3)
        pen.text((left+4, top+42), f"{r}.{i}", fill=0)
        with Image.open(folder / (name + ".jpg")) as im:
            out.paste(im.crop((x-145, y-58, x+260, y+43)), (left+65, top))
        pen.line((left+210, top+97, left+210, top+106), fill=0)
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((1278, 2300, 1800, 2404)), (10, 700))
        out.paste(im.crop((1047, 2380, 1950, 2484)), (545, 700))
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((1985, 2701, 2150, 2804)), (365, 700))
    out.save(folder / "cesser.png")


def main():
    path = ROOT / "texts/transcription.txt"
    rows = {r: record(path, r + ":") for r in [*MARKS, "V23", "V26"]}
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    other = table(kv / "key.tsv")
    for r, (i, *_) in MARKS.items():
        print(r, i, rows[r][i-1], rows[r][max(0, i-4):i+3])
    for r in ("V24", "V25"):
        i = MARKS[r][0]
        assert rows[r][i-1] == "Dp"
        assert record(ROOT / "retest_C/v_pass2.txt", r+":")[i-1] == "Dx"
    assert record(kv / "transcription_f152r.txt", "f152r_L07")[20] == "UNK"
    assert record(ROOT / "texts/r_pass1.txt", "R31:")[3] == "Dx"
    assert record(ROOT / "texts/r_pass1.txt", "R14:")[11] == "Dx"
    assert other["DBL"] == "a"
    changes = {"V24": {8: "qui", 9: "m", 16: other["DBL"], 28: "[a]"},
               "V25": {23: "[n]a", 37: "c", 38: other["DBL"]},
               "V26": {9: "m", 15: "", 16: "", 21: "s", 36: "d"}}
    for r in ("V24", "V25", "V18", "H7", "R30", "R09", "R14"):
        changes.setdefault(r, {})[MARKS[r][0]] = "ss"

    assert record(path, "V30:")[-1] == "L"
    changes["R09"].update({26: k["L"], 28: other["DBL"], 29: k["w"]})

    def span(r, start, end):
        pairs = [(i, k.get(t, "?")) for i, t in enumerate(rows[r], 1) if start <= i <= end]
        s = "".join(changes.get(r, {}).get(i, v) for i, v in pairs)
        print(r, start, end, "".join(v for _, v in pairs), "->", s)
        return s

    assert span("H7", 18, 22) == "puisse"
    assert span("V18", 1, 6) == "possede"
    assert span("R30", 31, 34) == "aussi"
    assert span("R09", 23, 34) == "aussimaloupis"
    assert span("R14", 11, 16) == "essient"
    assert span("R31", 4, 11) == "derendre"
    assert span("V23", 33, 44) + span("V24", 1, 2) == "ienfeizinsanze"
    result = span("V24", 8, 36) + span("V25", 1, 39) + span("V26", 1, 37)
    print(result)
    assert result == ("quimasseuraauoirescript[a]lesfairecessertoutefoysdecelail[n]arienestefaict"
                      "carpresentementieuiensdereceuoirlresde")


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

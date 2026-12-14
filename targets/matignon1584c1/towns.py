"""Reconcile the approach to the four-battles passage. Run here with optional crop directory."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image
    with Image.open(folder / "rlow.jpg") as lo, Image.open(folder / "r151.jpg") as hi:
        out = Image.new("L", (1450, 486), 255)
        out.paste(lo.crop((480, 602, 1930, 933)))
        out.paste(hi.crop((652, 1743, 1202, 1836)), (0, 335))
        out.paste(lo.crop((896, 814, 1446, 907)), (560, 335))
        out.paste(lo.crop((507, 269, 819, 362)), (1120, 335))
        out.save(folder / "towns.png")


def main():
    key = table(ROOT / "key.tsv")
    alt = table(ROOT / "contributor_tydverk/key.tsv")
    t = ROOT / "texts"
    def read(src):
        return {i: record(t / src, f"R{i}:") for i in (18, 25, 30, 31, 32, 33)}
    a, b, c = map(read, ("r_pass1.txt", "r_pass2.txt", "transcription.txt"))
    for r in (a, b, c):
        print("speaker groups", r[18][6:11], r[33][11:16], "following", r[33][16:25])
    assert b[18][8:11] == b[33][13:16] == ["6", "3", "n"]
    assert key[b[18][6]] == key[b[33][11]] == "l"
    assert c[25][:3] == c[33][13:16] == ["6^", "3h", "n"]
    assert c[31] == b[31][:21] + ["e", "6", "w"] + b[31][21:23] + ["W"] + b[31][23:]
    assert c[33][16:25] == "± Dp tt 3h oo X n 4 oo".split()
    assert alt["Q9"] == key["Dp"] == "que"
    assert c[32][0] == "D" and c[32][17] == "Y"
    assert alt["P4"] == "g" and alt["C4"] == "a"
    def test(n, start, stop, edits, expected):
        tokens = c[n][start-1:stop]
        old = "".join(key[s] for s in tokens)
        new = "".join(edits.get(i, key[s]) for i, s in enumerate(tokens, start))
        print(n, start, stop, old, "->", new)
        assert new == expected
        return new

    test(30, 35, 47, {39: alt["SLH"]}, "queilznuleuoulo")
    test(31, 1, 47, {22: "", 23: "", 24: "", 27: "", 33: alt["DBL"]},
         "ntederendrelesuilesdeseureteainsaucontraire")
    test(32, 1, 31, {1: "qui", 22: alt["P4"]}, "quilzontresoludelesfienguadertant")
    test(33, 1, 13, {3: alt["DBL"]}, "etacequeadictle")
    test(33, 17, 25, {17: alt["DBL"], 20: alt["Q9"], 24: alt["P4"]}, "aquelquesungs")
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))


if __name__ == "__main__":
    main()

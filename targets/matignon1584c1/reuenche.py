"""Contrast en and ne and replay the reported condition on Matignon f. 151v."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1450, 700), 255)
    pen = ImageDraw.Draw(out)
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((747, 929, 2197, 1450)))
        for j, (label, x, y) in enumerate([
            ("V07 en", 1342, 1100), ("V09 en", 2148, 1260), ("V11 ne", 826, 1349),
            ("V06 fort", 2110, 1042), ("V07 faisoit", 1392, 1105), ("V08 un ?", 880, 1149)]):
            u, v = j % 3 * 480, 525 + j//3 * 87
            pen.text((u+5, v+30), label, fill=0)
            out.paste(im.crop((x-171, y-36, x+210, y+44)), (u+83, v))
            pen.line((u+254, v+76, u+254, v+84), fill=0)
    out.save(folder / "reuenche.png")


def main():
    t = ROOT / "texts"
    kv = ROOT / "contributor_tydverk"
    k, other = table(ROOT / "key.tsv"), table(kv / "key.tsv")
    rows = {i: record(t / "transcription.txt", f"V{i:02}:") for i in range(6, 12)}
    for p in (t / "transcription.txt", ROOT / "retest_C/v_pass1.txt", ROOT / "retest_C/v_pass2.txt"):
        for line, pos, pair in [(7, 14, ["e", "//"]), (9, 42, ["e", "//"]), (11, 1, ["//", "e"])]:
            ts = record(p, f"V{line:02}:")
            assert ts[pos-1:pos+1] == pair, (p, line, ts[pos-1:pos+1])
    for n, pair in [(7, "EPS SLH"), (9, "EPS SLH"), (11, "SLH EPS")]:
        line = record(kv / "transcription_f151v.txt", f"f151v_V{n:02}")
        assert (" " + pair + " ") in (" " + " ".join(line) + " ")
    assert other["SLH"] == "n" and other["P4"] == "g"
    assert record(ROOT / "retest_C/v_pass2.txt", "V08:")[21] == "e"
    assert rows[6][32:34] == ["D", "o"]
    assert record(ROOT / "retest_C/v_pass2.txt", "V06:")[32] == "oo"
    assert record(kv / "transcription_f151v.txt", "f151v_V07")[15] == "CY"
    edits = {
        6: {19: "m", 26: "m", 33: k["oo"], 34: "", 41: other["CY"]},
        7: {15: other["SLH"], 16: other["CY"], 32: "m"},
        8: {3: "[?]", 22: k["e"], 26: "x"},
        9: {21: "qui", 23: "m", 30: other["DBL"], 32: "[?]", 43: other["SLH"]},
        10: {14: "qui"},
        11: {1: other["SLH"], 11: other["P4"], 16: "m"},
    }
    def span(n, start, stop):
        ts = rows[n][start-1:stop]
        old = "".join(k[x] for x in ts)
        new = "".join(edits[n].get(i, k[x]) for i, x in enumerate(ts, start))
        print(f"V{n:02}.{start}-{stop}", old, "->", new)
        return new

    assert span(6, 10, 43) + span(7, 1, 7) == "deuoictdemeurerimpunyilsalterafortetdist"
    a = span(7, 8, 37) + span(8, 1, 26)
    assert a == "quesilonenfaisoitprendreoumourirun[?]ilauroictreuenchededeux"
    print("if transposed", a.replace("lonen", "lonne"))
    assert span(8, 27, 44) + span(9, 1, 36) == "ceprinceatousioursacesteheurealabouchequilmonteraac[?]eual"
    assert span(9, 37, 43) + span(10, 1, 26) == "silonentreprentchosequiluadesolaise"
    assert span(10, 27, 39) + span(11, 1, 20) == "touctesfoysieneluyenuoygrandmoyen"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

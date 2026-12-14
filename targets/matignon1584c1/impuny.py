"""Test the slashed oval and the transition from the four battles to the threat."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1440, 732), 255)
    pen = ImageDraw.Draw(out)
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((758, 602, 2198, 1073)))
    panels = [
        ("V06.8", "v151", 1080, 1024), ("V03.30", "v151", 1791, 834),
        ("R25.41", "rlow", 1823, 319), ("R30.28", "rlow", 1268, 663),
        ("R14.10", "r151", 776, 1523), ("V05.28", "v151", 1774, 972),
        ("V01.38", "v151", 2049, 692), ("V02.39", "v151", 1917, 748),
        ("V04.35", "v151", 2017, 917)]
    for j, (label, name, x, y) in enumerate(panels):
        u, v = 480*(j % 3), 475 + 85*(j//3)
        pen.text((u+4, v+34), label, fill=0)
        with Image.open(folder / (name + ".jpg")) as im:
            out.paste(im.crop((x-175, y-39, x+220, y+39)), (u+74, v))
        pen.line((u+249, v+74, u+249, v+84), fill=0)
    out.save(folder / "impuny.png")


def main():
    key = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    other = table(kv / "key.tsv")
    text = ROOT / "texts/transcription.txt"
    rows = {r: record(text, r+":") for r in ("R14", "R25", "R30", "V01", "V02", "V03", "V04", "V05", "V06")}
    assert other["SLH"] == "n" and other["P4"] == "g"
    for r, i, filed in [("V06", 8, "A"), ("V03", 30, "A"), ("R25", 41, "D"),
                         ("R30", 28, "D"), ("R14", 10, "4")]:
        assert rows[r][i-1] == filed
    alt = record(kv / "transcription_f151v.txt", "f151v_V03")
    assert "".join(other[t] for t in alt[16:24]) == "garnison"
    v2 = record(ROOT / "retest_C/v_pass1.txt", "V02:")
    assert "6 e z f PP ft e oo" in " ".join(v2)
    v4 = record(kv / "transcription_f151v.txt", "f151v_V04")
    assert "".join(other[t] for t in v4[3:11]) == "uouloict"
    # Local trials only. Brackets flag uncertain signs, not a statistical score.
    changes = {
        "R14": {3: "m", 2: "a", 4: "a", 7: "a", 10: "n", 12: "ss"},
        "R25": {41: "n"},
        "R30": {27: "g", 28: "n", 33: "ss"},
        "V01": {38: "[s]", 39: ""},
        "V02": {4: "[Mr]", 7: "b", 30: "m", 32: "", 33: ""},
        "V03": {1: "m", 6: "qui", 20: "[?]", 23: "g", 24: "a", 25: "r", 30: "n", 36: "m"},
        "V04": {10: "o"},
        "V05": {1: "m", 28: "n", 29: "g", 30: "[?]", 35: "m", 38: "a"},
        "V06": {5: "e", 7: "[?]", 8: "n", 19: "m", 26: "m"},
    }

    def span(r, start, end):
        ts = rows[r][start-1:end]
        old = "".join(key.get(x, "?") for x in ts)
        new = "".join(changes[r].get(i, key.get(x, "?")) for i, x in enumerate(ts, start))
        print(r, start, end, old, "->", new)
        return new

    assert span("R14", 1, 16) == "lamainabonessient"
    assert span("R25", 35, 41) == "opinion"
    assert span("R30", 19, 34) == "iayrecongneuaussi"
    assert span("V01", 32, 42) + span("V02", 1, 21) == "surlin[s]tanceque[Mr]debelieurefeictau"
    assert span("V02", 22, 29) == "leroyhlasles"
    assert span("V02", 30, 46) + span("V03", 1, 19) == "meurtresetbrulementzquiontestefaictz"
    assert span("V03", 20, 42) + span("V04", 1, 2) == "[?]lagarnisondepuymiroldont"
    assert span("V04", 3, 40) + span("V05", 1, 26) == (
        "leleroyuouloictqueiusticefeustfaictelaqueleluymesmesdeuoictdesirerestant")
    assert span("V05", 27, 40) + span("V06", 1, 30) == "ung[?]tresmalaisacteet[?]nedeuoictdemeurerimpuny"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

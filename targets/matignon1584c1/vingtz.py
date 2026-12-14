"""Compare the b-shaped x proposal with seven passages, including the Comiac numbers."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table

# Centers in the four Gallica details in NOTES. These are individual judgments.
SITES = {
    "R04": (21, "r151", 1028, 846),
    "R22": (45, "rlow", 1825, 102),
    "V08": (26, "v151", 1584, 1174),
    "V16": (43, "v151", 2141, 1724),
    "V22": (30, "v151", 1794, 2147),
    "V28": (28, "v151", 1737, 2591),
    "H6": (33, "h152", 1412, 1133),
}


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1440, 595), 255)
    draw = ImageDraw.Draw(out)
    for j, (row, (i, name, x, y)) in enumerate(SITES.items()):
        with Image.open(folder / (name + ".jpg")) as im:
            out.paste(im.crop((x-190, y-38, x+139, y+38)), (80, j*84))
        draw.text((7, j*84+32), f"{row}.{i}", fill=0)
        draw.line((270, j*84+72, 270, j*84+82), fill=0)
    with Image.open(folder / "v151.jpg") as v:
        out.paste(v.crop((1210, 2440, 2210, 2634)), (430, 0))
        out.paste(v.crop((761, 2514, 1761, 2706)), (430, 200))
        out.paste(v.crop((1550, 2076, 2180, 2185)), (430, 400))
    with Image.open(folder / "r151.jpg") as r:
        out.paste(r.crop((833, 802, 1665, 884)), (430, 510))
    out.save(folder / "vingtz.png")


def main():
    path = ROOT / "texts/transcription.txt"
    kv = ROOT / "contributor_tydverk"
    k, alt = table(ROOT / "key.tsv"), table(kv / "key.tsv")
    rows = {r: record(path, r + ":") for r in [*SITES, "R23", "V17", "V27", "V29"]}
    assert all(rows[r][p-1] == "6" for r, (p, *_) in SITES.items())
    second = record(ROOT / "retest_C/v_pass2.txt", "V27:")
    assert second[-14:-8] == "M R e n M e".split()
    assert rows["V27"][26:32] == "M Dp e n M e".split()
    other = record(kv / "transcription_f151v.txt", "f151v_V28")
    assert other[-15:] == "DIA EPS CAPOM D7 D6 HG D7 DOT3 C4 SH CG DIA C4 DOT3 CAPOM".split()
    assert rows["V28"][24] == "3" and alt["P4"] == "g"
    changes = {
        "R04": {36: alt["P4"]}, "V17": {1: "qui"}, "V22": {31: "qui"},
        "V27": {28: k[second[-13]], 33: "qui"},
        "V28": {25: "", 32: alt["P4"]}, "V29": {3: "m"}}
    for row, (i, *_) in SITES.items():
        changes.setdefault(row, {})[i] = "x"

    def span(r, start, end):
        pairs = [(i, k.get(t, "?")) for i, t in enumerate(rows[r], 1) if start <= i <= end]
        new = "".join(changes.get(r, {}).get(i, value) for i, value in pairs)
        print(r, start, end, "".join(value for _, value in pairs), "->", new)
        return new

    assert span("R04", 16, 38) == "lieulxetfortzderouergue"
    assert span("R22", 44, 47) + span("R23", 1, 2) == "expres"
    assert span("V08", 23, 26) == "deux"
    assert span("V16", 39, 43) + span("V17", 1, 5) == "ceulxquisont"
    assert span("V22", 26, 37) == "ceulxquisesont"
    assert span("H6", 29, 33) == "doulx"
    joined = span("V27", 19, 40) + span("V28", 1, 38) + span("V29", 1, 8)
    print(joined)
    assert joined == "auliendetrentequilzestoientilzsontapresentplusdesixuingtzdanssamaison"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

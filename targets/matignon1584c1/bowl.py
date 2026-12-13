"""Replay every filed 3h tt pair and the end of the warning before Comiac."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table

# Centers in the four image details listed in NOTES. H6 is the control.
SITES = {
    "R01": (18, "r151", 1017, 676),
    "R13": (16, "r151", 1006, 1445),
    "R15": (9, "r151", 776, 1578),
    "R20": (11, "r151", 855, 1934),
    "R22": (2, "rlow", 584, 122),
    "R32": (32, "rlow", 1598, 799),
    "V20": (1, "v151", 800, 1980),
    "H6": (1, "h152", 243, 1050),
}


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1460, 698), 255)
    pen = ImageDraw.Draw(out)
    panels = [(f"{r}.{i}", name, x, y) for r, (i, name, x, y) in SITES.items()]
    panels += [("V06.7", "v151", 1036, 1019), ("V19.36", "v151", 2092, 1934),
               ("V20.13", "v151", 1144, 1997), ("V18.2", "v151", 831, 1853)]
    for j, (label, name, x, y) in enumerate(panels):
        u, v = 365*(j % 4), 119*(j//4)
        pen.text((u+6, v+54), label, fill=0)
        with Image.open(folder / (name + ".jpg")) as im:
            out.paste(im.crop((x-95, y-59, x+190, y+53)), (u+76, v))
        pen.line((u+171, v+106, u+171, v+116), fill=0)
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((734, 1748, 2194, 2089)), (0, 357))
    out.save(folder / "bowl.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {s.split(":")[0]: s.split()[1:] for s in (ROOT / "texts/transcription.txt").read_text().splitlines()
            if s.startswith(("R", "V", "H")) and ":" in s}
    hits = [(r, i+1) for r, ts in rows.items() for i in range(len(ts)-1) if ts[i:i+2] == ["3h", "tt"]]
    assert hits == [(r, p[0]) for r, p in SITES.items()]
    assert record(kv / "transcription_f152r.txt", "f152r_L06")[:3] == ["CAPOM", "C3", "HSH"]
    assert rows["V06"][6:9] == ["3", "A", "e"]
    assert record(ROOT / "texts/r_pass2.txt", "R22:")[3:6] == ["6", "e", "6^"]
    for r, i in hits:
        print(r, i, " ".join(rows[r][i-1:i+5]), "ol ->", "ol" if r == "H6" else "quil")
    edits = {
        "R01": {17: alt["P4"]}, "R13": {26: alt["DBL"], 27: "m"},
        "R22": {4: "m", 6: "", 7: "", 8: ""}, "V06": {7: "qui", 8: "n", 19: "m", 26: "m"},
        "V18": {3: "ss", 20: ""}, "V19": {2: "m", 11: "l", 14: alt["P4"]},
        "V20": {7: "b", 11: alt["SLH"], 13: "[r]", 22: alt["DBL"], 37: ""},
    }
    for r, i in hits:
        if r != "H6":
            edits.setdefault(r, {})[i] = "qui"

    def span(r, start, end):
        ts = rows[r][start-1:end]
        new = "".join(edits.get(r, {}).get(i, k.get(t, "?")) for i, t in enumerate(ts, start))
        print(r, start, end, new)
        return new

    assert span("R01", 17, 25) == "gquilplaise"
    assert span("R13", 16, 33) == "quilpleustasamaieste"
    assert span("R15", 7, 15) == "etquilfault"
    assert span("R20", 11, 16) == "quilnyfa"
    assert span("R22", 2, 14) == "quilmeprioit"
    assert span("R32", 28, 41) == "tantquilzpouront"
    assert span("H6", 1, 7) == "olicter"
    assert span("V06", 7, 30) == "quinedeuoictdemeurerimpuny"
    assert span("V18", 1, 38) + span("V19", 1, 17) == (
        "possededutoutquesilnestdesuelopeethorsdesmainsdetelesgens")
    assert span("V19", 18, 36) + span("V20", 1, 36) == (
        "ilnefaultpasespererquilfacebienny[r]iendebonaleseruiceduleroyet")
    assert span("V20", 37, 42) == "repos"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

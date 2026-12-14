"""Join H1–H7 on f.152r and compare the alternatives for soubz main."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1520, 989), 255)
    draw = ImageDraw.Draw(out)
    with Image.open(folder / "h152.jpg") as im:
        out.paste(im.crop((90, 646, 1610, 1260)))
    for j, (label, name, x, y) in enumerate([
        ("H2.36", "h152", 1446, 838), ("R12.36", "r151", 1700, 1372),
        ("H1.32", "h152", 1274, 760), ("H5.27", "h152", 1041, 1026),
        ("V19.2", "v151", 862, 1910), ("H6.25", "h152", 1134, 1113),
        ("H5.31", "h152", 1164, 1037), ("H5.5", "h152", 298, 972),
        ("H3.1", "h152", 212, 837),
    ]):
        u, v = (j % 3)*506, 623+(j//3)*121
        draw.text((u+7, v+50), label, fill=0)
        with Image.open(folder / (name+".jpg")) as im:
            out.paste(im.crop((x-165, y-55, x+275, y+53)), (u+62, v))
        draw.line((u+227, v+108, u+227, v+118), fill=0)
    out.save(folder / "bayonne.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {s.split(":")[0]: s.split()[1:] for s in (ROOT / "texts/transcription.txt").read_text().splitlines()
            if s.startswith(("R", "V", "H")) and ":" in s}
    def other(i):
        return record(kv / "transcription_f152r.txt", f"f152r_L0{i}")
    hits = [(r, j+1) for r, ts in rows.items() for j in range(len(ts)-3)
            if ts[j:j+4] == ["6", "4", "7", "n"]]
    assert hits == [("V19", 2), ("H5", 27)]
    assert other(5)[25:30] == ["D6", "C4", "D7", "DOT3", "DBL"]
    assert other(2)[-4:] == ["WAV2", "HSH", "EPS", "C4"]
    assert rows["H2"][35:38] == ["z", "tt", "e"]
    assert rows["R12"][35:38] == ["zz", "tt", "s"]
    assert other(6)[:9] == ["CAPOM", "C3", "HSH", "D7", "SC", "D7", "SH", "EPS", "R2"]
    assert rows["H6"][33:] == ["[R", "+", "e]"]
    assert rows["H5"][30] == rows["H5"][4] == "±"
    middle = "".join(k[t] for t in rows["H5"][27:30])
    for first in (k[rows["H5"][26]], "m"):
        for last in (k[rows["H5"][30]], alt["DBL"], "e"):
            print(first + middle + last, "DBL agrees" if last == alt["DBL"] else "DBL differs")
    edits = {
        "H1": {4: "m", 16: "par", 17: "m", 22: alt["D9"], 30: alt["D9"], 38: "qui"},
        "H2": {36: "par"},
        "H3": {1: "[d]", 9: alt["DBL"], 12: "d", 19: "n", 23: alt["DBL"], 28: "[u]", 35: "l"},
        "H4": {5: "r", 13: "[q]", 21: alt["DBL"], 26: "[ss]", 31: "qui", 37: "l"},
        "H5": {5: alt["DBL"], 9: "", 27: "m", 31: alt["DBL"]},
        "H6": {1: "[s]o", 5: "[i]t", 8: "m", 33: "x", 34: "", 35: "", 36: ""},
        "H7": {2: "m", 9: "m", 21: "ss", 23: "m"},
        "V19": {2: "m"},
    }
    def run(r, start=1, stop=None):
        return "".join(edits[r].get(i, k.get(t, "?")) for i, t in enumerate(rows[r], 1)
                       if i >= start and (stop is None or i <= stop))
    assert run("V19", 2, 5) == run("H5", 27, 30) == "main"
    for i, expected in enumerate([
        "leroyhlmadictqueleroyluyaparmisdebastirauboucaultquil",
        "pretendsestreoprertdanssesterresiayparlea",
        "[d]eshabitansdebayonnequeiaytro[u]ezenuolontedeso",
        "posersiieuoy[q]cesoictabone[ss]ientquiyueuilefaire",
        "trauailerienefaudraysoubzmainalesenfaire",
        "[s]olic[i]termesemblantquecestleplusdoulx",
        "empeschementquelonypuissemetre",
    ], 1):
        r = f"H{i}"
        print(r, run(r))
        assert run(r) == expected


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

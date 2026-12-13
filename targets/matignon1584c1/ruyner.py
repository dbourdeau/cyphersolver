"""Check voleurs, ruyner and the line breaks in the reported speech."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1510, 721), 255)
    draw = ImageDraw.Draw(out)
    with Image.open(folder / "r151.jpg") as im:
        out.paste(im.crop((425, 1392, 1935, 1720)))
    for j, (label, x, y) in enumerate([
        ("R02.48", 1720, 733), ("R15.33", 1562, 1578), ("V12.23", 1497, 1440),
        ("R14.43", 1752, 1507), ("R15.1", 532, 1577), ("R19.31", 1290, 1846),
        ("R13.41", 1775, 1440), ("R16.27", 1318, 1648), ("R16.33", 1486, 1648),
    ]):
        u, v = (j % 3)*503, 337+127*(j//3)
        name = "v151.jpg" if label.startswith("V") else "r151.jpg"
        draw.text((u+3, v+51), label, fill=0)
        with Image.open(folder / name) as im:
            out.paste(im.crop((x-145, y-53, x+284, y+54)), (u+66, v))
        draw.line((u+211, v+107, u+211, v+118), fill=0)
    out.save(folder / "ruyner.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {s.split(":")[0]: s.split()[1:] for s in (ROOT / "texts/transcription.txt").read_text().splitlines()
            if s.startswith(("R", "V", "H")) and ":" in s}
    hits = [(r, j+1) for r, ts in rows.items() for j in range(len(ts)-6)
            if ts[j:j+2] == ["X", "3h"] and ts[j+3:j+6] == ["e", "z", "f"]]
    assert hits == [("R02", 46), ("R15", 31), ("V12", 21)]
    p2 = ROOT / "texts/r_pass2.txt"
    assert record(p2, "R14:")[-4:] == ["4", "tt", "e", "W"]
    assert record(p2, "R15:")[:6] == ["R", "X", "a", "//", "e", "R"]
    assert record(p2, "R15:")[-6:] == ["oo", "tt", "4", "7", "tt", "g3"]
    assert record(p2, "R16:")[26:33] == ["R", "e", "n", "ft", "e", "R", "4"]
    a = alt["DBL"]
    edits = {
        "R02": {48: "l", 53: "qui"}, "V12": {23: "l"}, "R19": {},
        "R13": {16: "qui", 26: a, 27: "m", 41: "[e]", 45: ""},
        "R14": {2: a, 3: "m", 4: a, 7: a, 10: "n", 12: "ss", 23: "m",
                36: "n", 43: "a", 45: "es"},
        "R15": {1: "r", 4: "n", 9: "qui", 16: "n", 33: "l", 38: ""},
        "R16": {6: "n", 13: "n", 22: "m", 27: "r", 28: "e", 36: a, 37: alt["P4"]},
    }

    def span(r, start, stop):
        ts = rows[r][start-1:stop]
        result = "".join(edits[r].get(j, k.get(t, "?")) for j, t in enumerate(ts, start))
        print(r, start, stop, " ".join(ts), "->", result)
        return result

    for r, start in hits:
        assert span(r, start, start+6) == "uoleurs"
    assert span("R02", 38, 53) == "etautresuoleursqui"
    assert span("R13", 1, 45) == "ctquesilzuoyoientquilpleustasamaiesteyfairem[e]tre"
    assert span("R14", 1, 34) == "lamainabonessientilzsiemployeroient"
    assert span("R14", 35, 45) == "ensembleales"
    assert span("R15", 1, 6) == span("R19", 31, 36) == "ruyner"
    assert span("R15", 7, 43) == "etquilfaultnecraindrequeasesuoleurslailz"
    assert span("R16", 1, 42) == "ueulantreprendrelesarmesetrentreralaguerre"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

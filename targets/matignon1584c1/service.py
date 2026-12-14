"""Compare the two command groups, two forks and the reported answer on f.151r."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1510, 993), 255)
    draw = ImageDraw.Draw(out)
    with Image.open(folder / "rlow.jpg") as im:
        out.paste(im.crop((425, 192, 1935, 726)))
    for j, (r, src, x, y) in enumerate([
        ("R23.5", "rlow", 675, 187), ("R29.14", "rep5730", 1095, 551),
        ("R29.19", "rlow", 1145, 595), ("R10.35", "r151", 1580, 1233),
        ("R26.33", "rep7230", 849, 127), ("R30.33", "rep7230", 476, 680),
        ("R27.16", "rep5730", 1170, 266), ("R29.36", "rep7230", 1050, 551),
        ("R30.8", "rep5730", 633, 688),
    ]):
        u, v = 502*(j % 3), 537+152*(j//3)
        draw.text((u+2, v+60), r, fill=0)
        with Image.open(folder / (src+".jpg")) as im:
            if src.startswith("rep"):
                panel = im.crop((x-192, y-65, x+228, y+65))
            else:
                panel = im.crop((x-96, y-32, x+114, y+33)).resize((420, 130))
            out.paste(panel, (u+73, v))
        draw.line((u+265, v+130, u+265, v+143), fill=0)
    out.save(folder / "service.png")


def main():
    k = table(ROOT / "key.tsv")
    alt = table(ROOT / "contributor_tydverk/key.tsv")
    rows = {s.split(":")[0]: s.split()[1:] for s in (ROOT / "texts/transcription.txt").read_text().splitlines()
            if s.startswith(("R", "V", "H")) and ":" in s}
    assert [(r, i) for r, ts in rows.items() for i, t in enumerate(ts, 1)
            if t == "lam"] == [("R23", 5), ("R29", 14)]
    assert rows["R23"][4:8] == rows["R29"][13:17] == ["lam", "4", "n", "D"]
    assert rows["R26"][32] == rows["R30"][32] == "dx"
    assert record(ROOT / "texts/r_pass1.txt", "R26:")[32] == "Y"
    assert record(ROOT / "texts/r_pass2.txt", "R30:")[7:10] == ["J", "T", "7"]
    edits = {
        "R23": {5: "m", 9: "[e]"},
        "R25": {18: "[s]", 19: "", 20: "m", 24: "qui", 41: "n", 42: "m"},
        "R26": {10: "e", 33: alt["QC"], 34: "q"},
        "R27": {18: "", 19: "", 25: ""},
        "R28": {21: alt["DBL"], 22: "m", 35: "n"},
        "R29": {2: "[x]", 14: "m", 19: "m", 27: "m", 34: "n"},
        "R30": {7: alt["DBL"], 8: "[J]", 9: "", 10: "", 11: "", 12: "", 13: "",
                27: alt["P4"], 28: "n", 33: "ss"},
    }

    def span(r, a, b):
        r = f"R{r}"
        ts = rows[r][a-1:b]
        new = "".join(edits.get(r, {}).get(i, k.get(t, "?")) for i, t in enumerate(ts, a))
        print(r, a, b, "".join(k.get(t, "?") for t in ts), "->", new)
        return new

    assert span(23, 3, 13) == "comand[e]ment"
    assert span(24, 30, 42) + span(25, 1, 5) == "ieluyfeisrespponce"
    assert span(25, 6, 42) == "queieseroystre[s]maryquileustcesteopinionm"
    assert span(26, 1, 40) == "aisqueienedebuoysseruicequeauleroyseuletquequandle"
    assert span(27, 1, 44) == "cieletlaterresedeburoietrenuersarsurmeses"
    assert span(28, 1, 40) == "paulesienefailiroisiamaisdentreprendreet"
    assert span(29, 1, 33) == "e[x]acuterlescomandemansdesamaieste"
    assert span(29, 34, 40) + span(30, 1, 17) == "nezlantfailira[J]dire"
    assert span(30, 18, 34) == "queiayrecongneuaussi"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

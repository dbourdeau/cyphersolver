"""Replay the warning on f. 151v with positions in the filed transcription."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1460, 590), 255)
    pen = ImageDraw.Draw(out)
    with Image.open(folder / "v151.jpg") as im:
        out.paste(im.crop((734, 1536, 2194, 1896)))
        for j, (label, x, y) in enumerate([
            ("V15.42", 2077, 1650), ("V18.3", 871, 1865),
            ("V15.10", 1120, 1631), ("V15.29", 1715, 1643),
            ("V17.26", 1712, 1793), ("V17.35", 1972, 1793),
            ("V16.18", 1320, 1704), ("V17.29", 1794, 1792),
        ]):
            u, v = 365*(j % 4), 365+112*(j//4)
            pen.text((u+5, v+45), label, fill=0)
            out.paste(im.crop((x-106, y-49, x+172, y+45)), (u+80, v))
            pen.line((u+186, v+94, u+186, v+103), fill=0)
    out.save(folder / "prince.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {r: record(ROOT / "texts/transcription.txt", f"V{r}:") for r in range(14, 18)}
    second = record(ROOT / "retest_C/v_pass2.txt", "V16:")
    assert second == rows[16][:27] + ["P"] + rows[16][27:-1] + ["6^"]
    other = record(kv / "transcription_f151v.txt", "f151v_V16")
    assert other[13:17] == ["RI", "EPS", "D6", "IF"]
    assert other[24:30] == ["FF", "INT", "C3", "WAV2", "HSH", "SC"]
    assert record(ROOT / "retest_C/v_pass1.txt", "V14:")[22] == "rho"
    assert record(ROOT / "retest_C/v_pass2.txt", "V17:")[16] == "8"
    # [] = uncertain value, + = extra sign in pass two, empty = omitted.
    changes = {
        14: {18: "m", 23: k["rho"], 30: "[i]", 44: alt["P4"]},
        15: {3: "[e]", 10: "[u]", 22: alt["DBL"], 42: "ss"},
        16: {11: alt["DBL"], 16: "", 17: "", 28: "+"+k[second[27]]+k["3h"],
             32: "[e]", 35: "m", 38: "par", 43: "x"},
        17: {1: "qui", 17: k["8"], 20: "m", 23: "par", 26: "m",
             29: "[e]", 35: "[p|m]", 38: "qui"},
    }
    for r, start, expected in [
        (14, 16, "ilmesemblequeleroydo[i]btbienprendrega"),
        (15, 1, "rd[e]etquelea[u]ctoriteilplairaasamaiesteluylaisser"),
        (16, 1, "prendreestantceprincetant+poulc[e]aumalparceulx"),
        (17, 1, "quisontpresdeluyetmesmesparcemis[e]rable[p|m]inquile"),
    ]:
        parts = []
        for i, sign in enumerate(rows[r][start-1:], start):
            value = changes[r].get(i, k.get(sign, "?"))
            if i in changes[r]:
                print(f"V{r}.{i}", sign, "->", value or "(omit)")
            parts.append(value)
        result = "".join(parts)
        print(result)
        assert result == expected


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

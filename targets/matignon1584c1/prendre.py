"""Audit the three P f e groups, with the payment clause on f.151r."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1500, 746), 255)
    draw = ImageDraw.Draw(out)
    with Image.open(folder / "r151.jpg") as im:
        out.paste(im.crop((441, 863, 1941, 1155)))
    with Image.open(folder / "h152.jpg") as im:
        out.paste(im.crop((123, 711, 1623, 842)), (0, 298))
    for j, (label, x, y) in enumerate([
        ("H2.1", 226, 784), ("H2.15", 684, 802), ("R06.30", 1400, 967),
        ("R05.14", 920, 910), ("R06.37", 1555, 967), ("R05.41", 1594, 900),
        ("R07.34", 1478, 1031), ("R08.18", 985, 1094), ("R08.25", 1198, 1091),
    ]):
        u, v = 500*(j % 3), 432+104*(j//3)
        draw.text((u+6, v+43), label, fill=0)
        with Image.open(folder / ("h152.jpg" if j < 2 else "r151.jpg")) as im:
            out.paste(im.crop((x-152, y-45, x+274, y+48)), (u+65, v))
        draw.line((u+217, v+93, u+217, v+101), fill=0)
    out.save(folder / "prendre.png")


def main():
    k = table(ROOT / "key.tsv")
    kv = ROOT / "contributor_tydverk"
    alt = table(kv / "key.tsv")
    rows = {s.split(":")[0]: s.split()[1:] for s in (ROOT / "texts/transcription.txt").read_text().splitlines()
            if s.startswith(("R", "V", "H")) and ":" in s}
    hits = [(r, j+1) for r, ts in rows.items() for j in range(len(ts)-2) if ts[j:j+3] == ["P", "f", "e"]]
    assert hits == [("R06", 30), ("H2", 1), ("H2", 15)]
    h = record(kv / "transcription_f152r.txt", "f152r_L02")
    assert h[:3] == h[14:17] == ["INT", "IF", "EPS"]
    assert "".join(alt[t] for t in h[13:19]) == "oprert"
    first = ROOT / "texts/r_pass1.txt"
    second = ROOT / "texts/r_pass2.txt"
    assert record(first, "R05:")[41:44] == ["D", "e", "W"]
    assert record(second, "R05:")[10] == "dx"
    assert record(second, "R08:")[22:26] == ["D", "e", "W", "6"]
    assert record(second, "R07:")[14] == "4"
    edits = {
        "R05": {11: "ss", 15: "", 32: "[e]", 41: "d"},
        "R06": {20: "n", 26: alt["DBL"], 37: "[e]", 38: "n"},
        "R07": {15: "[a]", 34: "n"},
        "R08": {3: "[?]", 9: "n", 18: alt["P4"], 21: "n", 25: "", 34: alt["DBL"], 39: "n"},
    }
    def span(r, a, b):
        tokens = rows[r][a-1:b]
        new = "".join(edits.get(r, {}).get(i, k.get(t, "?")) for i, t in enumerate(tokens, a))
        print(r, a, b, new)
        return new
    assert span("H2", 1, 7) == "pretend"
    assert span("H2", 14, 19) == "oprert"
    assert span("R05", 1, 51) == "etaleurlaisserprendrepiedencest[e]prouincedesortequeies"
    assert span("R06", 1, 49) == "aydecertainquesiloncontinuealesprendre[e]npayementetque"
    assert span("R07", 1, 47) == "leroyneseresoluedi[a]ueoirpromptementilnyaurasenechau"
    assert span("R08", 1, 32) == "ce[?]ouilznesurpreignentdesplaces"
    assert span("R08", 33, 48) == "zarilznetaschent"


if __name__ == "__main__":
    main()
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))

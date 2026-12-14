"""Test the damaged R18/19 join without training on the proposed reading."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image
    out = Image.new("L", (720, 660), 255)
    for name, bounds, dest in [
        ("mot7230", (840, 0, 1440, 180), (0, 0)),
        ("mot5790", (40, 160, 760, 320), (0, 180)),
        ("chose11", (0, 20, 720, 180), (0, 340)),
        ("mot5790", (40, 160, 760, 320), (0, 500)),
    ]:
        with Image.open(folder/(name+".jpg")) as im:
            panel = im.convert("L").crop(bounds)
            if dest[1] == 500:
                panel = panel.point(lambda g: 255 if g >= 80 else 0)
            out.paste(panel, dest)
    out.save(folder/"chose.png")


def main():
    t = ROOT / "texts"
    key = table(ROOT / "key.tsv")
    alt = table(ROOT / "contributor_tydverk/key.tsv")
    rows = {r[:-1]: signs for r, *signs in
            (s.split() for s in (t/"transcription.txt").read_text().splitlines())}
    hits = {}
    for r, signs in rows.items():
        for i in range(len(signs)-4):
            group = signs[i:i+5]
            values = [key.get(x, "?") for x in group]
            if values[0] == "c" and values[3:] == ["s", "e"]:
                hits[r, i+1] = "".join(values)
                print(r, i+1, *group, hits[r, i+1])
    assert hits == {("R11", 23): "chose", ("R19", 3): "cu?se",
                    ("V10", 9): "chose", ("V14", 6): "chose"}
    labels = list(rows)
    for name in ("transcription.txt", "r_pass1.txt", "r_pass2.txt"):
        a, b = [record(t/name, r+":") for r in ("R18", "R19")]
        print(name, *a[-6:], "|", *b[:7])
        assert a[-2:] == b[:2] == ["D", "e"]
    assert [(a,b) for a,b in zip(labels, labels[1:])
            if rows[a][-2:] == rows[b][:2]] == [("R18","R19")]
    last = record(t/"r_pass2.txt", "R18:")[-5:]
    assert last == ["6", "e", "zz", "D", "e"]
    end = "".join(alt["WAV2"] if x == "zz" else key[x] for x in last)
    assert end == "peude"
    for middle in ("ho", "au", "es"):
        start = "".join(key[x] for x in rows["R19"][:3]) + middle + "se"
        print(end, "|", start)
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))


if __name__ == "__main__":
    main()

"""Test two complementary gaps against the archived common column."""
import csv
from pathlib import Path
import sys

from concordance import CROPS, reconcile, windows

HERE = Path(__file__).parent
# A local trial only. Do not use these to score the window search.
LOCAL = {("B1", 1): "ن", ("C1", 6): "خ", ("A1", 19): "ن",
         ("A2", 2): "م", ("A2", 5): "ت"}


def run():
    bands, table = reconcile()
    assert table == (HERE / "concordance.tsv").read_text(encoding="utf8")
    for ending in ("وي", "يع"):
        hits = []
        for (band, i), row in windows(bands, 3):
            word = "".join(r[1] for r in row)
            if word[1:] == ending:
                hits.append((band, i, word))
        print(ending, hits)
        if ending == "وي":
            assert hits == [("A1", 19, "?وي"), ("B1", 1, "?وي"),
                            ("C1", 1, "نوي"), ("G2", 1, "نوي")]
        else:
            assert hits == [("A2", 2, "?يع"), ("E1", 1, "ميع"),
                            ("H1", 5, "ميع"), ("Q1", 2, "ميع")]
    for (band, i), row in windows(bands, 6):
        word = "".join(r[1] for r in row)
        if word[1:3] == "وي":
            print("continued", band, i, word)

    def span(b, i, j, local=None):
        return "".join((local or {}).get((b, k), bands[b][k-1][1]) for k in range(i, j+1))

    # The three Arabic letters after B1 are a reading of ordinary writing.
    plain = "لبخ"
    left = span("B1", 1, 3) + plain
    right = span("C1", 1, 6)
    assert (left, right) == ("?ويلبخ", "نويلب?")
    assert len(left) == len(right) == 6
    assert all(a == b or "?" in (a, b) for a, b in zip(left, right))
    print("agreement before completion", [i for i, (a, b) in enumerate(zip(left, right), 1)
                                         if a == b != "?"])
    assert all(bands[b][i-1][3] == "?" for b, i in LOCAL)
    assert span("B1", 1, 3, LOCAL) + plain == span("C1", 1, 6, LOCAL)
    for word in ("نويلبخ", "نويبلح"):
        print("C1 conflicts", word, [i for i, (a, b) in enumerate(zip(right, word), 1)
                                    if a != "?" and a != b])
    for b, i, j in [("B1", 1, 3), ("C1", 1, 6), ("A1", 19, 25), ("A2", 1, 7)]:
        print(b, span(b, i, j), span(b, i, j, LOCAL))
    # Force the values outside the passages that suggested them.
    for name, letter in [("jay", "ن"), ("hook", "خ"), ("hook", "ت")]:
        forced = {(b, i): letter for b, row in bands.items()
                  for i, r in enumerate(row, 1) if r[0] == name}
        print("transfer", name, letter,
              [(b, i, span(b, max(1, i-1), min(len(bands[b]), i+4), forced)) for b, i in forced])
    assert span("A2", 1, 7, LOCAL) == "وميعتين"
    assert span("B2", 13, 18, {("B2", 14): "ن"}) == "حناقري"


def sheet(folder):
    from PIL import Image, ImageDraw
    with (HERE / "concordance.tsv").open(encoding="utf8") as f:
        coords = {(r["band"], int(r["index"])): (int(r["x"]), int(r["y"]))
                  for r in csv.DictReader(f, delimiter="\t")}
    out = Image.new("RGB", (1220, 1010), "white")
    draw = ImageDraw.Draw(out)
    for b, i, j, box, x, y in [
        ("B1", 1, 3, (0, 80, 380, 285), 15, 35),
        ("C1", 1, 6, (842, 0, 1375, 178), 585, 35),
        ("A1", 19, 25, (0, 153, 505, 365), 15, 285),
        ("B2", 13, 18, (401, 217, 917, 411), 585, 285),
        ("A2", 1, 7, (1070, 316, 1500, 521), 15, 535),
        ("B3", 1, 4, (1167, 348, 1500, 521), 585, 535),
        ("H1", 5, 8, (1035, 163, 1374, 357), 15, 790),
        ("P1", 5, 8, (610, 110, 902, 311), 585, 790),
    ]:
        view, _, height = CROPS[b[0]]
        with Image.open(folder / (b[0]+".jpg")) as im:
            assert im.size == (1500, height)
            out.paste(im.crop(box), (x, y))
        draw.text((x, y-31), f"{b} / view {view}", fill="black")
        for k in range(i, j+1):
            u = coords[b, k][0] + x - box[0]
            color = "red" if (b, k) in LOCAL else "navy"
            draw.text((u-4, y-19), str(k), fill=color)
            draw.line((u, y-6, u, y+20), fill=color)
    out.save(folder / "kernels.png")


if __name__ == "__main__":
    run()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))

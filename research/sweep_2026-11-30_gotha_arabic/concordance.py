"""Reconcile six Paris tables and compare equal-length spans on different views."""
from collections import Counter, defaultdict
import csv
from itertools import combinations
from pathlib import Path
import sys

import incense
import parallels
import resins
import witnesses
import nushadir

HERE = Path(__file__).parent
CROPS = {**incense.SOURCES, **resins.CROPS, **parallels.CROPS,
         **witnesses.CROPS, **nushadir.CROPS, "Q": (24, "2600,1530,1650,650", 591)}
# Do not join across ordinary Arabic or even across line breaks in this search.
BREAKS = {("A1", 11), ("B2", 18), ("P1", 8), ("P2", 3)}
# Previous prose proposals that were separate from their original tables.
SUPPLEMENT = {("H1", 1): "لا", ("G2", 3): "ح"}
# Local hypotheses only. The earlier 'staff' and 'teeth' labels are retained.
REVISED = {("C1", 14): "و", ("E4", 8): "ر", ("E4", 20): "ش"}


def view(band):
    return CROPS[band[0]][0]


def reconcile():
    coords, changes = {}, dict(SUPPLEMENT)
    sources = defaultdict(list)
    for stem in ("incense", "resins", "parallels", "witnesses", "ladan", "nushadir"):
        with (HERE / (stem + ".tsv")).open(encoding="utf8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                b = r.get("row", r.get("band"))
                k = (b, int(r["index"]))
                entry = (int(r["x"]), int(r["y"]), r.get("shape", r.get("sign")))
                assert coords.setdefault(k, entry) == entry
                assert stem not in sources[k]
                sources[k].append(stem)
                local = r.get("local", r.get("proposal", "."))
                if local != ".":
                    assert changes.setdefault(k, local) == local
    assert changes.keys() <= coords.keys() and REVISED.keys() <= coords.keys()
    assert len(coords) == 342
    table = ["view\tband\tindex\tx\ty\tshape\tcommon\tearlier\tproposed\tsources"]
    spans = defaultdict(list)
    for (b, i), (x, y, s) in sorted(coords.items()):
        assert i == len(spans[b])+1
        common = parallels.NEW.get(s, "?")
        prev = changes.get((b, i), common)
        new = REVISED.get((b, i), prev)
        spans[b].append((s, common, prev, new))
        src = ",".join(sources[b, i])
        table.append(f"{view(b)}\t{b}\t{i}\t{x}\t{y}\t{s}\t{common}\t{prev}\t{new}\t{src}")
    return spans, "\n".join(table) + "\n"


def windows(spans, n):
    for b, row in spans.items():
        for start in range(len(row)-n+1):
            if any((b, j) in BREAKS for j in range(start+1, start+n)):
                continue
            yield (b, start+1), row[start:start+n]


def score(a, b):
    return tuple(sum(x[k] == y[k] != "?" for x, y in zip(a, b)) for k in range(4))


def audit(spans):
    hist = defaultdict(Counter)
    for b, row in spans.items():
        for s, _, _, new in row:
            hist[s][new] += 1
    print("views, bands, labels", len(set(map(view, spans))), len(spans), len(hist))
    for k in (1, 2, 3):
        print("column", k, "unknown", sum(r[k] == "?" for a in spans.values() for r in a))
    different = Counter("filled" if a == "?" else "changed"
                        for row in spans.values() for _, a, _, b in row if a != b)
    print("common to proposed", different)
    for s, cases in sorted(hist.items()):
        if len(cases) > 1 or "?" in cases:
            print(s, dict(cases))
    for (b, i), (d, j) in combinations([("C1", 8), ("D1", 7), ("E4", 5)], 2):
        print(b, d, score(spans[b][i-1:i+13], spans[d][j-1:j+13]))
    for n in (6, 14):
        pairs = [(score(x, y), a, b) for (a, x), (b, y) in combinations(windows(spans, n), 2)
                 if view(a[0]) != view(b[0])]
        print(n, "positions,", len(pairs), "cross-view pairs")
        if n == 14:
            for k in (0, 1, 2):
                print("column", k, "best", sorted(pairs, key=lambda p: -p[0][k])[:4])
        else:
            print("five common matches", sum(s[1] == 5 for s, a, b in pairs))
            print("lion comparison", next(s for s, a, b in pairs if a == ("E4", 20) and b == ("K2", 1)))
    for b, i, n in [("C1", 8, 14), ("D1", 7, 14), ("E4", 5, 14), ("E4", 20, 6), ("K2", 1, 6)]:
        print(b, i, *("".join(r[k] for r in spans[b][i-1:i-1+n]) for k in (1, 2, 3)))


def sheet(folder):
    from PIL import Image, ImageDraw
    panel = Image.new("RGB", (1550, 1110), "white")
    draw = ImageDraw.Draw(panel)
    for band, start, end, y, highlight in [
        ("C1", 8, 21, 30, [14]), ("D1", 7, 20, 220, []),
        ("E4", 5, 18, 410, [8]), ("Q2", 1, 10, 600, []),
        ("E4", 20, 25, 790, [20]), ("K2", 1, 6, 965, []),
    ]:
        tag = band[0]
        with Image.open(folder / (tag + ".jpg")) as im:
            assert im.size == (1500, CROPS[tag][2])
            with (HERE / "concordance.tsv").open(encoding="utf8") as f:
                positions = {int(r["index"]): (int(r["x"]), int(r["y"]))
                             for r in csv.DictReader(f, delimiter="\t") if r["band"] == band}
            top = max(0, min(im.height-130, positions[start][1]-65))
            panel.paste(im.crop((0, top, 1500, top+130)), (25, y))
        draw.text((25, y-26), f"{band}  /  view {view(band)}", fill="black")
        for i in range(start, end+1):
            x = positions[i][0] + 25
            color = "red" if i in highlight else "navy"
            draw.text((x-5, y-24), str(i), fill=color)
            draw.line((x, y-10, x, y+22), fill=color)
    panel.save(folder / "concordance.png")


if __name__ == "__main__":
    bands, text = reconcile()
    if "--emit" in sys.argv:
        print(text, end="")
    else:
        assert text == (HERE / "concordance.tsv").read_text(encoding="utf8")
        audit(bands)
        if len(sys.argv) == 2:
            sheet(Path(sys.argv[1]))

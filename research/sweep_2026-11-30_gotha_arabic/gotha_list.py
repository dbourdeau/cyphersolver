"""Compare a previously published Paris trial with plain Arabic in Gotha 34v."""
from collections import defaultdict
import csv
from itertools import permutations
from pathlib import Path
import sys

from kernels import LOCAL

HERE = Path(__file__).parent
# Gotha order. Spaces, hamza and final alif maqsura normalized as in the Paris trial.
ITEMS = ("نويلبخ", "مقلازرق", "سندروس", "حصالبانذكر")
ORDERS = list(permutations(range(4)))


def phrase(order, fold=False):
    word = "و".join(ITEMS[i] for i in order)
    return word.replace("ذ", "د") if fold else word


def elsewhere(rows, cautious):
    # A view counts at most once per candidate. A view may support multiple values.
    counts = defaultdict(lambda: defaultdict(set))
    for r in rows:
        if r["view"] != "69" and r["earlier"] != "?":
            counts[r["shape"]][r["earlier"]].add(r["view"])
    key = {}
    for name, choices in counts.items():
        best = max(map(len, choices.values()))
        winners = [letter for letter, views in choices.items() if len(views) == best]
        if len(winners) == 1 and (not cautious or (best >= 2 and len(choices) == 1)):
            key[name] = winners[0]
    return key


def compare():
    with (HERE / "concordance.tsv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    paris = [r for r in rows if r["view"] == "69"]
    assert [r["band"] for r in paris] == ["C1"]*23 + ["C2"]*9
    readings = {}
    for cautious in (True, False):
        key = elsewhere(rows, cautious)
        readings["strict" if cautious else "vote"] = "".join(
            key.get(r["shape"], "?") for r in paris)
    readings["common"] = "".join(r["common"] for r in paris)
    readings["previous"] = "".join(LOCAL.get((r["band"], int(r["index"])), r["proposed"])
                                    for r in paris)
    best = (0, 2, 1, 3)
    for label, value in readings.items():
        assert len(value) == 32
        for fold in (False, True):
            scores = {}
            for order in ORDERS:
                target = phrase(order, fold)
                assert len(target) == len(value)
                scores[order] = sum(a == b for a, b in zip(value, target))
            top = max(scores.values())
            winners = [o for o in scores if scores[o] == top]
            print(label, "fold" if fold else "literal", "unknown", value.count("?"),
                  "Gotha", scores[tuple(range(4))], "best", top, winners,
                  "runner-up", max(s for s in scores.values() if s < top))
            assert winners == [best]
    table = ["band\tindex\tshape\tstrict\tvote\tcommon\tprevious\tgotha_item\tgotha"]
    items = [i+1 for j, i in enumerate(best) for _ in range(len(ITEMS[i]) + bool(j))]
    for i, (r, letter) in enumerate(zip(paris, phrase(best))):
        table.append("\t".join([r["band"], r["index"], r["shape"],
                               *(v[i] for v in readings.values()), str(items[i]), letter]))
    return "\n".join(table) + "\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("RGB", (1540, 2605), "white")
    draw = ImageDraw.Draw(out)
    for source, size, box, x, y, label in [
        ("74", (1836, 2580), (114, 478, 1033, 1311), 15, 32, "Gotha 34v / image 74"),
        ("74", (1836, 2580), (320, 1455, 908, 2070), 942, 32, "Gotha / circle below"),
        ("intro", (1500, 1373), (0, 348, 1500, 939), 15, 897, "Paris view 69 / prose before the list"),
        ("C", (1500, 318), (0, 0, 1500, 318), 15, 1525, "Paris / C1 and C2 with the following Arabic"),
        ("after", (1500, 1065), (0, 300, 1500, 1000), 15, 1880, "Paris view 70 / resumption after the alphabet table"),
    ]:
        with Image.open(folder / (source+".jpg")) as im:
            assert im.size == size
            out.paste(im.crop(box), (x, y))
        draw.text((x, y-21), label, fill="black")
    # Boundaries in the two Paris bands, using the coordinates in concordance.tsv.
    with (HERE / "concordance.tsv").open(encoding="utf8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            key = r["band"], int(r["index"])
            if key in {("C1", 1), ("C1", 7), ("C1", 14), ("C1", 22), ("C2", 1)}:
                x, y = int(r["x"])+15, 1525+int(r["y"])-69
                draw.text((x-15, y), "%s.%s" % key, fill="red")
                draw.line((x, y+12, x, y+25), fill="red")
    out.save(folder / "gotha_list.png")


if __name__ == "__main__":
    text = compare()
    if "--emit" in sys.argv:
        (HERE / "gotha_list.tsv").write_text(text, encoding="utf8")
    else:
        assert text == (HERE / "gotha_list.tsv").read_text(encoding="utf8")
        if len(sys.argv) == 2:
            sheet(Path(sys.argv[1]))

"""Revisit Paris A and B and compare K and P with plain Arabic on views 12 and 95."""
from pathlib import Path
import sys

import incense
import parallels

CROPS = {
    "T": (12, "698,2670,1720,796", 694),
    "V": (95, "2550,510,1630,780", 718),
}
# Coordinates in T, right to left. The ordinary Arabic dam is outside the run.
T = [
    ("three", 1335), ("angle", 1294), ("plus", 1260), ("angle", 1209),
    ("fork", 1165), ("comb", 1119), ("pair", 1068), ("three", 1032), ("plus", 995),
]
# Preserve the old names and show every departure from the shared trial.
PROPOSALS = {
    "angle": "ج", "stem": "ف", "loop": "م", "staff": "ش", "star": "ه",
}


def audit():
    old = {(ref, i): (x, y, name) for ref, i, x, y, name in incense.rows()}
    old.update({("T1", i): (x, 480, name) for i, (name, x) in enumerate(T, 1)})
    output = ["band\tindex\tx\ty\tshape\tfirst_trial\tparallels_key\tproposal\treading"]
    def span(ref, first, last):
        result = []
        for i in range(first, last+1):
            x, y, name = old[ref, i]
            original = incense.TRIAL.get(name, "?")
            common = parallels.NEW.get(name, "?")
            add = PROPOSALS.get(name, ".")
            value = common if add == "." else add
            output.append(f"{ref}\t{i}\t{x}\t{y}\t{name}\t{original}\t{common}\t{add}\t{value}")
            result.append(value)
        return "".join(result)

    hen = span("T1", 1, 9)
    plant = span("A1", 12, 17)
    donkey = span("B2", 19, 19) + span("B3", 1, 7)
    assert (hen, plant, donkey) == ("دجاجهسودا", "كفمريم", "حماراشهب")
    groups = {}
    for ref, i, x, y, name in parallels.rows():
        groups.setdefault(ref, []).append(name)
    # Test a prediction using the common values, before the two special qaf readings.
    for ref, start, expected in (("K1", 1, "قشربيضنعام"), ("P1", 12, "قطاسود")):
        shapes = groups[ref][start-1:start-1+len(expected)]
        assert shapes[0] == "flag"
        base = "".join(parallels.NEW[s] for s in shapes)
        assert base == "ن" + expected[1:]
        assert parallels.LOCAL[ref, start] == expected[0]
        print(ref, base, "=>", expected)
    assert [s for s, _ in T[-4:]] == groups["P1"][-3:] + ["plus"]
    assert [s for s, _ in T[-4:]] == groups["L2"] + ["plus"]
    print(hen, plant, donkey)
    return "\n".join(output)+"\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("RGB", (1500, 1520), "white")
    draw = ImageDraw.Draw(out)
    top = 0
    for tag, (view, region, height) in CROPS.items():
        im = Image.open(folder / (tag+".jpg"))
        if im.size != (1500, height):
            raise ValueError(tag)
        draw.text((12, top), f"{tag}  BnF Arabe 2764, Gallica {view}, {region}", fill="black")
        top += 25
        out.paste(im, (0, top))
        if tag == "T":
            for i, (_, x) in enumerate(T, 1):
                draw.text((x-4, top+524), str(i), fill="red")
        top += height+20
    out.save(folder / "witnesses.png")


if __name__ == "__main__":
    result = audit()
    target = Path(__file__).with_suffix(".tsv")
    if sys.argv[1:] == ["--write"]:
        target.write_text(result, encoding="utf8")
    else:
        assert result == target.read_text(encoding="utf8")
        if len(sys.argv) == 2:
            sheet(Path(sys.argv[1]))

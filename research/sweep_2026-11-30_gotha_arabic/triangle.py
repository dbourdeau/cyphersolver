"""Recheck Gotha 106v rows 3–4 against the end of the Paris second writing."""
from difflib import SequenceMatcher
from pathlib import Path
import sys

from fifth import distance

HERE = Path(__file__).parent
# Physical order left to right, as in the November files.
POSITIONS = {
    "G3": "loop195 S304 9366 |||430 9480 Tri524 |557 9584 S631 3690 3746 9793 9831 X885 9926 |955",
    "G4": "V660 9751 ta820 ra854 fa878 ayn906 ||944",
    "E": "angle65 cross110 ||152 9195 9230 ||268 loop315 S370 dots417 9459 |||518 9576 Tri616 |657 9697 ayn784 3845 3898 9950 9986 X1033 91078 ||1116 91158 91198 ||||1261 31315 ||1357",
    "F": "V637 9680 ta724 ra767 fa810 ayn847 ||884 arch944 X1010 ta1054 |1090 |||1130 |1170 91201 ||1247 91297 bend1335",
}


def parse(text):
    result = []
    for token in text.split():
        # Numeric labels are one character. All other labels are alphabetic or bars.
        cut = 1 if token[0].isdigit() else len(token.rstrip("0123456789"))
        name, x = token[:cut], int(token[cut:])
        assert not result or x > result[-1][1]
        result.append((name, x))
    return result


def load(file):
    rows = {}
    for line in (HERE / file).read_text(encoding="utf8").splitlines():
        if not line or line.startswith("#"):
            continue
        key, *tokens = line.split()
        out = []
        for token in tokens:
            if token.startswith("x_"):
                continue
            if out and set(token + out[-1]) == {"|"}:
                out[-1] += token
            else:
                out.append(token)
        rows[key] = out
    return rows


def fit(a, b):
    # Align the whole Gotha line to every nonempty contiguous Paris span.
    return min((distance(a, b[i:j]), i+1, j) for i in range(len(b))
               for j in range(i+1, len(b)+1))


def report():
    g = load("A1299_tokens_v2.txt")
    old = load("BnF2764_view76_tokens.txt")["E"]
    new = {k: [name for name, x in parse(row)] for k, row in POSITIONS.items()}
    assert new["E"][14:-1] == old
    assert new["G4"] == g["106v_r4"] == new["F"][:7]
    original = g["106v_r3"]
    assert new["G3"] == ["Tri" if t == "Tbar" else t for t in original]
    for a, b in [(original, old), (original, new["E"]), (new["G3"], new["E"])]:
        print("whole", len(a), len(b), round(SequenceMatcher(None, a, b).ratio(), 3),
              "best span", fit(a, b))
    g["106v_r3"] = new["G3"]
    for key in ("E", "F"):
        row = new[key]
        for direction, seq in [("forward", row), ("reverse", row[::-1])]:
            print(key, direction, sorted((fit(a, seq), k) for k, a in g.items()))
    for left, right in [("G3", "E"), ("G4", "F")]:
        a, b = new[left], new[right]
        best = fit(a, b)[0]
        spans = [(i+1, j) for i in range(len(b)) for j in range(i+1, len(b)+1)
                 if distance(a, b[i:j]) == best]
        print(left, best, spans)
        assert (best, spans) == ((3, [(7, 22), (7, 23)]) if left == "G3" else (0, [(1, 7)]))
        for omit in ("|", "|9"):
            x, y = ([s for s in row if s[0] not in omit] for row in (a, b))
            print("omit", omit, x, fit(x, y), fit(x, y[::-1]))
        strict = a.copy()
        if left == "G3":
            strict[0], strict[5] = "angular", "Tbar"
        else:
            strict[4] = "dotted"
        print("separate shapes", fit(strict, b))



def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("RGB", (1500, 725), "white")
    draw = ImageDraw.Draw(out)
    for key, top, left, y, right, bottom in [
        ("G3", 35, 120, 697, 1000, 806), ("E", 214, 0, 984, 1460, 1098),
        ("G4", 403, 535, 813, 1000, 932), ("F", 595, 590, 1099, 1420, 1222)
    ]:
        with Image.open(folder / ("218.jpg" if key.startswith("G") else "first76.jpg")) as im:
            out.paste(im.crop((left, y, right, bottom)), (15, top))
        draw.text((15, top-32), key, fill="black")
        for i, (_, x) in enumerate(parse(POSITIONS[key]), 1):
            u = 15+x-left
            draw.text((u, top-9), str(i), anchor="mb", fill="navy")
            draw.line((u, top-7, u, top), fill="red")
    out.save(folder / "triangle.png")


if __name__ == "__main__":
    report()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))

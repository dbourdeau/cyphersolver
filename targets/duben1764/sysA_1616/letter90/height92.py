"""Measure the last figures of selected K 259 groups on 92R."""
import csv
import json
from hashlib import sha256
from pathlib import Path
import re
from statistics import median
import sys

from PIL import Image

HERE = Path(__file__).resolve().parent
TEST = [(15, 10), (15, 11), (16, 1)]


def positions():
    merged = {int(s[3:5]): re.findall(r"\d+", s[6:]) for s in
              (HERE / "c90R-93L_merged.txt").read_text().splitlines() if s.startswith("92R")}
    path = HERE / "../../kvant_90R-93L/r31_2026-12-09/transcription_90R_93L_D.tsv"
    with path.open() as f:
        d = {int(r["line"][1:]): r["groups"].split() for r in
             csv.DictReader(f, delimiter="\t") if r["page"] == "00092_R"}
    with (HERE / "figures92.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            line, group, x, y = map(int, row.values())
            ref = line, group
            a, b = merged[line][group-1], d[line][group-1-int(line == 3 and group > 6)]  # D omits g6
            assert a[-1] in "79" and (a[-1] == b[-1] or ref in TEST), (ref, a, b)
            yield ref, "?" if ref in TEST else a[-1], x, y


def height(im, x, y, fraction):
    box = im.crop((x-17, y-36, x+17, y+46))
    values = list(box.get_flattened_data() if hasattr(box, "get_flattened_data") else box.getdata())
    ordered = sorted(values)
    dark, light = ordered[len(values)//50], ordered[9*len(values)//10]
    cut = light - fraction*(light-dark)
    rows = [j for j in range(box.height)
            if sum(v < cut for v in values[j*34:(j+1)*34]) >= 3]
    # Ignore isolated ink from neighboring digits, allowing small gaps.
    starts = [rows[0]]
    ends = []
    for a, b in zip(rows, rows[1:]):
        if b-a > 4:
            ends.append(a)
            starts.append(b)
    ends.append(rows[-1])
    return max(b-a+1 for a, b in zip(starts, ends))


def main(path):
    digest = sha256(path.read_bytes()).hexdigest()
    if digest != "28a513bc1240bc30f3d1c8e5df08a9aae5ba02574ccfdd56f1baa685b1557ce4":
        print("Warning, different JPEG", digest)
    im = Image.open(path).convert("L")
    assert im.size == (6728, 4424)
    points = list(positions())
    print("contrast dx   7(n/median/max)   9(n/median/max)  9s_above_max7   15g10 15g11 16g1")
    for fraction in (.2, .3, .4, .5, .6):
        for dx in (0, -3, 3):
            heights = {ref: height(im, x+dx, y, fraction) for ref, label, x, y in points}
            controls = {k: [heights[r] for r, label, x, y in points if label == k] for k in "79"}
            print(fraction, dx, *[(len(c), median(c), max(c)) for c in controls.values()],
                  sum(h > max(controls["7"]) for h in controls["9"]), *[heights[r] for r in TEST])


def compare_readings():
    base = HERE.parent
    key = json.loads((base / "keyc02/key_c02.json").read_text())
    changes = json.loads((base / "keyc02/key_c02_changes.json").read_text())
    for change in changes:
        if change["group"] in {"167", "369"}:
            print(change)
    line = next(s for s in (HERE / "c90R-93L_merged.txt").read_text().splitlines()
                if s.startswith("92R15 "))
    groups = re.findall(r"\d+", line[6:])[8:13]
    assert groups == "184 367 167 621 555".split()
    for g10, g11 in [("367", "167"), ("369", "167"), ("369", "168"), ("369", "169")]:
        groups[1:3] = [g10, g11]
        print(" ".join(groups), "".join(key[g][0] for g in groups))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
    compare_readings()

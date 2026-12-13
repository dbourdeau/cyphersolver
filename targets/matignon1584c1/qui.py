"""Test the long slant ending in a loop in Matignon ff. 151–152."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table

# Visual assignments after screening. x,y near the loop in the NOTES crops.
SITES = {
    "R02": [(53, 1860, 714)], "R25": [(24, 1287, 325)], "R32": [(1, 550, 791)],
    "V03": [(6, 975, 795)], "V09": [(21, 1420, 1235)], "V10": [(14, 1260, 1295)],
    "V11": [(34, 1810, 1379)], "V17": [(1, 813, 1783), (38, 2057, 1799)],
    "V24": [(8, 1060, 2272)], "V27": [(33, 1912, 2522)],
    "H1": [(38, 1503, 771)], "H4": [(31, 1188, 973)],
}


def source(row):
    return {"R": "r151" if row == "R02" else "rlow", "V": "v151", "H": "h152"}[row[0]]


def screen(folder, max_aspect=.95):
    import cv2
    import numpy as np
    images = {}
    for name in ("r151", "rlow", "v151", "h152"):
        a = cv2.imread(str(folder / (name + ".jpg")), 0)
        images[name] = a
        hits = []
        for threshold in (130, 165, 195):
            _, labels, stats, _ = cv2.connectedComponentsWithStats((a < threshold).astype("uint8"))
            for i in np.flatnonzero((stats[:, 2] > 45) & (stats[:, 2] < 125) & (stats[:, 3] < 85)):
                x, y, w, h, _ = map(int, stats[i])
                if not .27 < h/w < max_aspect:
                    continue
                v, u = np.nonzero(labels[y:y+h, x:x+w] == i)
                if np.corrcoef(u, v)[0, 1] > .91 and not any(
                        abs(x+w-X) < 20 and abs(y+h-Y) < 20 for X, Y in hits):
                    hits.append((x+w, y+h))
        print(name, sorted(hits, key=lambda t: t[1]))
        if name == "v151" and max_aspect == 1.2:
            assert any(abs(x-1838) < 20 and abs(y-2158) < 20 for x, y in hits)
        for r, points in SITES.items():
            if source(r) == name:
                for i, x, y in points:
                    assert any(abs(x-X) < 25 and abs(y-Y) < 25 for X, Y in hits), (r, i)
    panels = [(f"{r}.{i}", source(r), x, y) for r in SITES for i, x, y in SITES[r]]
    panels += [("R26.38", "rlow", 1790, 392), ("R25 end", "rlow", 1823, 322),
               ("R25 mid", "rlow", 1100, 325), ("R25.9", "rlow", 817, 320)]
    strips = []
    for label, name, x, y in panels:
        strip = images[name][y-60:y+25, x-195:x+330].copy()
        cv2.line(strip, (195, 76), (195, 84), 0)
        strip = cv2.copyMakeBorder(strip, 0, 2, 104, 0, cv2.BORDER_CONSTANT, value=255)
        cv2.putText(strip, label, (3, 49), cv2.FONT_HERSHEY_SIMPLEX, .52, 0)
        strips.append(strip)
    assert cv2.imwrite(str(folder / "qui.png"), np.vstack(strips))


def main():
    key = table(ROOT / "key.tsv")
    path = ROOT / "texts/transcription.txt"
    rows = {r: record(path, r + ":") for r in list(SITES) + ["R03", "R26", "R28", "V28", "H2"]}
    sites = {(r, i) for r, points in SITES.items() for i, _, _ in points}
    assert len(sites) == 13
    for r, i in sites:
        assert rows[r][i-1] == ("o" if r == "V03" else "D")
    assert rows["R26"][37:39] == ["D", "tt"] and ("R26", 38) not in sites
    # Independent of the slant. All supplementary trial values listed here.
    extra = {"R03": {5: "n", 7: "n"}, "R25": {20: "m", 41: "n", 42: "m"},
             "R28": {21: "a", 22: "m"}, "V09": {23: "m", 30: "a"},
             "V24": {9: "m"}}

    def span(r, lo, hi):
        old, new = [], []
        for i in range(lo, hi+1):
            t = rows[r][i-1]
            old.append(key.get(t, "?"))
            new.append("qui" if (r, i) in sites else extra.get(r, {}).get(i, old[-1]))
        print(r, lo, hi, "".join(old), "->", "".join(new))
        return "".join(new)

    assert span("R02", 53, 53) + span("R03", 1, 8) == "quitiennent"
    assert rows["R25"][17:19] == ["6", "o"]
    assert span("R25", 6, 17) + key["oo"] + span("R25", 20, 34) == "queieseroystresmaryquileustceste"
    print("R25.18–19 trial only: 6 o -> oo (s)")
    assert span("R25", 35, 42) + span("R26", 1, 3) == "opinionmais"
    assert span("R28", 20, 25) == "iamais"
    assert span("R32", 1, 12) == "quilzontresolu"
    assert span("V03", 6, 19) == "quiontestefaictz"
    assert span("V09", 21, 30) == "quilmonteraa"
    assert span("V10", 14, 17) == "quilua"
    assert span("V11", 34, 37) == "quille"
    assert span("V17", 1, 5) == "quisont"
    assert span("V17", 38, 40) == "quile"
    assert span("V24", 8, 10) == "quima"
    assert span("V27", 33, 40) + span("V28", 1, 3) == "quilzestoient"
    assert span("H1", 38, 39) + span("H2", 1, 8) == "quilpretends"
    assert span("H4", 31, 32) == "quiy"
    if len(sys.argv) > 1:
        screen(Path(sys.argv[1]), 1.2 if "--wide" in sys.argv[2:] else .95)


if __name__ == "__main__":
    main()

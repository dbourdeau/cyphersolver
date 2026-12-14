"""Predict the middle letters of oHash and kinkTwo contexts without word breaks."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def contexts():
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    omit = {"oHash", "kinkTwo"}
    train, clear = [], set()
    for w in rows("word_alignment.tsv"):
        a, b = int(w["first"])-1, int(w["last"])
        if w["status"].startswith("clear"):
            clear.update(range(a, b))
        if omit.isdisjoint(signs[a:b]):
            train.append(w)
    mask = pattern_at(signs, sign_evidence(signs, train), 1, len(signs))[0]
    for i, s in enumerate(signs):
        if s in omit:
            assert mask[i] == "?"
            for radius in range(3, 8):
                if not clear.isdisjoint(range(i-radius, i+radius+1)):
                    break
                yield i+1, mask[i-radius:i+radius+1]


def main(paths):
    masks = list(contexts())
    counts = {key: Counter() for key in masks}
    ship = next(m for pos, m in masks if pos == 182 and len(m) == 11)
    print("ship mask", ship)
    assert ship == "unbar?od?q?"
    ships = Counter()
    for path in paths:
        pages = [re.sub("[^a-z]", "", normalize(p)) for p in path.read_text().split("\f")]
        for page, text in enumerate(pages, 1):
            for hit in re.finditer(r"(?=(bar.od.))", text):
                start = hit.start()
                if start >= 2:
                    ships[text[start-2:start], hit[1][3]] += 1
                if start and text[start-1] == "n" and text[start+7:start+8] == "q":
                    print("ship", path.name, page, text[max(0,start-8):start+20])
        for pos, mask in masks:
            radius = len(mask)//2
            query = re.compile("(?=(" + mask.replace("?", ".") + "))")
            for page, text in enumerate(pages, 1):
                for hit in query.finditer(text):
                    counts[pos, mask][hit[1][radius]] += 1
                    if pos == 525 and radius >= 5:
                        print(pos, radius, path.name, page, hit[1])
    print("ship prefixes", ships.most_common())
    print("with preceding un", [(k, v) for k, v in ships.items() if k[0] == ship[:2]])
    longest = {}
    for (pos, mask), hist in counts.items():
        if hist:
            print("centre", pos, mask, hist.most_common())
            longest[pos] = list(hist)
    print("longest", longest)
    print("eligible with no hits", sorted({p for p, _ in masks} - longest.keys()))


if __name__ == "__main__":
    main(map(Path, sys.argv[1:]))

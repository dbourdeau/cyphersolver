"""Search Somoza for the inner town clause without scoring either neighbor."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    signs = " ".join(row["reviewed_groups"] for row in rows("decipherment.tsv")).split()
    words = rows("word_alignment.tsv")
    omit = {normalize(w["reading"]) for w in words if 431 <= int(w["first"]) <= 456}
    for face in ("179r", "179v"):
        train = [w for w in words if w["from"].startswith(face)
                 and (int(w["last"]) < 417 or int(w["first"]) > 475)
                 and normalize(w["reading"]) not in omit]
        mask = pattern_at(signs, sign_evidence(signs, train), 431, 455)[0]
        print(face, "sign at 452", signs[451], "accepted training occurrences",
              [(i, w["reading"]) for w in train if w["status"] == "read"
               for i in range(int(w["first"]), int(w["last"])+1) if signs[i-1] == signs[451]])
        yield face, mask


def main(paths):
    queries = dict(masks())
    totals = {mask: Counter() for mask in queries.values()}
    print(queries)
    ties = {mask: Counter() for mask in totals}
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            raw = re.sub(r"(?<=[^\W\d_])- *\n *(?=[^\W\d_])", "", raw)
            words = re.findall("[a-z]+", normalize(raw))
            left = size = 0
            for right, word in enumerate(words):
                size += len(word)
                while size > 18:
                    size -= len(words[left])
                    left += 1
                if size != 18:
                    continue
                span = "".join(words[left:right+1])
                for mask, hist in totals.items():
                    cost = sum(a != "?" and a != b for a, b in zip(mask[7:], span, strict=True))
                    hist[cost] += 1
                    if cost == 1:
                        j = next(i for i, (a, b) in enumerate(zip(mask[7:], span))
                                 if a != "?" and a != b)
                        ties[mask][438+j] += 1
                    if cost <= 2:
                        print(path.name, page, mask, cost, words[left-1] if left else "-",
                              "|", " ".join(words[left:right+1]), "|",
                              words[right+1] if right+1 < len(words) else "-")
    for mask, hist in totals.items():
        print(mask, sum(hist.values()), sorted(hist.items()), "new exact hits by erasure", ties[mask])


if __name__ == "__main__":
    main([Path(p) for p in sys.argv[1:]])

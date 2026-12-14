"""Compare the two one-edit readings after personas in the town report."""
import re
import sys
from collections import Counter
from pathlib import Path

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def compare():
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    for face in ("179r", "179v"):
        train = [w for w in rows("word_alignment.tsv")
                 if w["from"].startswith(face) and w["to"].startswith(face)
                 and (int(w["last"]) < 417 or int(w["first"]) > 573)]
        mask = pattern_at(signs, sign_evidence(signs, train), 517, 531)[0]
        print(face, mask, [(link, distance(mask, "personas"+link+"los"))
                           for link in ("como", "ecomo", "que", "decomo")])


def scan(paths):
    counts = Counter()
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            raw = re.sub(r"(?<=[^\W\d_])- *\n *(?=[^\W\d_])", "", raw)
            words = re.findall("[a-z]+", normalize(raw))
            for i, word in enumerate(words):
                if word not in ("como", "commo"):
                    continue
                j = i - int(i > 0 and words[i-1] in ("e", "i"))
                link = " ".join(words[j:i+1])
                before = words[max(0, j-12):j]
                groups = []
                if before[-1:] == ["personas"]:
                    groups.append("personas")
                if any(w in ("supe", "supo", "supieron", "supimos", "sabiendo", "sauiendo")
                       and k+1 < len(before)
                       and before[k+1] in ("de", "del", "dellos", "dellas", "della")
                       for k, w in enumerate(before)):
                    groups.append("saber+de")
                if groups:
                    for group in groups:
                        counts[group, link] += 1
                    print(path.name, page, *groups, "|", *before, "|", link, "|", *words[i+1:i+9])
    print(counts)


if __name__ == "__main__":
    compare()
    scan(map(Path, sys.argv[1:]))

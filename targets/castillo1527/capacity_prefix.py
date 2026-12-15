"""Test the seven-sign capacity prefix at all offsets with and without de."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).replace("?", "").split()
    for face in ("179r", "179v"):
        train = [r for r in rows("word_alignment.tsv")
                 if r["from"].startswith(face) and r["to"].startswith(face)
                 and (int(r["last"]) < 137 or int(r["first"]) > 277)]
        mask = pattern_at(signs, sign_evidence(signs, train), 184, 201)[0]
        print(face, mask)
        for text in ("quinze bancos", "quinze vancos", "quinze toneles",
                     "quinze toneladas", "veynte toneladas", "quinta e otava"):
            letters = normalize(text.replace(" ", ""))
            costs = {185+i: distance(mask[2:2+i], letters) for i in range(1,len(mask)-1)}
            best = min(costs.values())
            print(text, "whole", costs[201], "prefix", best,
                  [i for i in costs if costs[i] == best])
        yield mask


def main(paths):
    front, back = masks()
    assert front[:9] == back[:9] == "deq?in?ae"
    if not paths:
        return
    queries = {"bare": front[2:9], "with de": front[:9]}
    for end in (9,11,12,13):
        for i in range(2,9):
            queries[i+184,end+183] = front[:i]+front[i+1:end]
    assert front[:11] == back[:11] and front[11:13] == "ne" and back[11:13] == "?e"
    queries["verso through 196"] = back[:7] + back[8:13]
    hits = {k:Counter() for k in queries}
    patterns = {k:re.compile("(?=("+q.replace("?", ".")+"))") for k,q in queries.items()}
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            text = re.sub("[^a-z]", "", normalize(raw))
            for k, regex in patterns.items():
                for match in regex.finditer(text):
                    hits[k][match[1]] += 1
                    if k in ("bare", (191,194), (192,192), (186,192)) or (k == (191,192) and
                            text.startswith(("bancos","uancos"), match.start()+8)):
                        i = match.start()
                        print(path.name, page, text[max(0,i-10):i], text[i:i+24])
    for k, counts in hits.items():
        print(k, queries[k], sum(counts.values()), len(counts), counts.most_common(8))


if __name__ == "__main__":
    main([Path(p) for p in sys.argv[1:]])

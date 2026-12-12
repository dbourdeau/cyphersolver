"""Join two masked spans on smallM, using the Academy volume (Gutenberg 56452)."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def records(path):
    body = path.read_text().split("NÚMERO 1.")[1].split("ERRATAS MÁS NOTABLES.")[0]
    print("body sha256", sha256(body.encode()).hexdigest())
    chunks = re.split(r"^ {15,}(\d+)\. *$", body, flags=re.M)
    assert list(map(int, chunks[1::2])) == list(range(2, 83))
    return dict(enumerate(chunks[::2], 1))


def lexicon(docs):
    origins = defaultdict(set)
    for n, text in docs.items():
        for w in re.findall(r"[^\W\d_]+", text):
            origins[normalize(w)].add(n)
    return dict(origins)


def partitions(mask, n, matches):
    for cuts in combinations(range(1, len(mask)), n-1):
        yield from product(*(matches(mask[i:j]) for i, j in
                             zip((0,) + cuts, cuts + (len(mask),))))


def main(path):
    docs = records(path)
    origins = lexicon(docs)
    print("forms", len(origins))
    for w in ("toneladas", "flete", "fletes", "fleyte", "fleytes"):
        print(w, sorted(origins.get(normalize(w), ())))
    counts = Counter(m.lower() for text in docs.values()
                     for m in re.findall(r"\b([a-z]?asta)\s+que\b", text, re.I))
    print("before que", counts)

    @lru_cache(None)
    def matches(mask):
        fit = re.compile(mask.replace("?", ".")).fullmatch
        return sorted(w for w in origins if len(w) == len(mask) and fit(w))

    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).split()
    assert signs[148] == signs[192] == "smallM"
    for face in ("179r", "179v"):
        train = [w for w in rows("word_alignment.tsv") if w["from"].startswith(face)
                 and (int(w["last"]) < 142 or int(w["first"]) > 204)]
        evidence = sign_evidence(signs, train)
        unit = pattern_at(signs, evidence, 193, 201)[0]
        freight = pattern_at(signs, evidence, 145, 155)[0]
        units = [p for n in (1, 2) for p in partitions(unit, n, matches)]
        print(face, unit, units)
        for drop in (False, True):
            mask = freight[:3] + freight[4:] if drop else freight
            for n in (1, 2, 3):
                phrases = list(partitions(mask, n, matches))
                pairs = [(p, u) for p in phrases for u in units
                         if "".join(p)[4-int(drop)] == u[0][0]]
                print(mask, n, len(phrases), "joined", len(pairs))
                if n == 2:
                    print("before", phrases)
                    print("after", [p for p, _ in pairs])
                    print("single document exclusions that remove all pairs",
                          [i for i in docs if not any(
                              all(origins[w] - {i} for w in p + u) for p, u in pairs)])


if __name__ == "__main__":
    main(Path(sys.argv[1]))

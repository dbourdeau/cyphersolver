"""Locate consecutive triples from separate printed texts without giving their lengths."""
from collections import defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from freight_pairs import lexicon, records
from freight_protocols import pages
from replay import rows


def triples(sources):
    index = {}
    for source, docs in sources.items():
        for page, text in docs.items():
            for m in re.finditer(r"(?<!\w)(?=([^\W\d_]+\s+[^\W\d_]+\s+[^\W\d_]+)\b)", text):
                phrase = " ".join(m[1].split())
                word = normalize(phrase.replace(" ", ""))
                node = index
                for c in word:
                    node = node.setdefault(c, {})
                node.setdefault("", set()).add((source, page, phrase))
    return index


def scan(index, mask, minimum):
    hits = defaultdict(set)
    for start in range(len(mask)):
        nodes = [index]
        known = 0
        for end, c in enumerate(mask[start:], start+1):
            if c == "?":
                nodes = [v for node in nodes for k, v in node.items() if k]
            else:
                known += 1
                nodes = [node[c] for node in nodes if c in node]
            if not nodes:
                break
            if known >= minimum:
                for node in nodes:
                    if "" in node:
                        hits[start+1, end].update(node[""])
    return hits


def main(first, second, academy):
    sources = {"I": pages(first, 64, 515, True), "II": pages(second, 6, 398, True),
               "Academy": records(academy)}
    index = triples(sources)
    for label, docs in sources.items():
        day = sorted({w for w in lexicon(docs) if re.fullmatch(".in.o", w)})
        print(label, "five-letter forms", day)
    for field, omit in (("cipher_groups", False), ("reviewed_groups", False),
                        ("reviewed_groups", True)):
        signs = " ".join(r[field] for r in rows("decipherment.tsv")).replace("?", "").split()
        for face in ("179r", "179v", "both"):
            train = [w for w in rows("word_alignment.tsv")
                     if (face == "both" or w["from"].startswith(face))
                     and (int(w["last"]) < 37 or int(w["first"]) > 96)]
            evidence = sign_evidence(signs, train)
            if omit:
                evidence.pop("closedEight", None)
            mask = pattern_at(signs, evidence, 1, 365)[0]
            print(field, face, "omit closedEight", omit, mask[61:88])
            hits = scan(index, mask, 7)
            for minimum in (7, 8, 9):
                spans = [(a, b) for a, b in hits if sum(c != "?" for c in mask[a-1:b]) >= minimum]
                pairs = [(a, b, c) for a, b in spans for d, c in spans if d == b+1]
                print(minimum, len(spans), "spans, adjacent", pairs)
                if minimum == 9:
                    for a, b, c in pairs:
                        print(sorted(hits[a, b]), sorted(hits[b+1, c]))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))

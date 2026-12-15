"""Search the town clause without using the two single-witness words or either title."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    for field in ("cipher_groups", "reviewed_groups"):
        signs = " ".join(r[field] for r in rows("decipherment.tsv")).replace("?", "").split()
        for face in ("179r", "179v"):
            train = [r for r in rows("word_alignment.tsv") if r["from"].startswith(face)
                     and r["to"].startswith(face) and int(r["last"]) < 533
                     and int(r["first"]) not in (356, 446, 492)]
            mask = pattern_at(signs, sign_evidence(signs, train), 547, 558)[0]
            print(field, face, mask)
            yield mask


def main(paths):
    queries = list(masks())
    assert all(re.fullmatch("s[i?]n", m[:3]) for m in queries)
    if not paths:
        return
    words = Counter()
    locations = defaultdict(list)
    pairs = Counter()
    sites = defaultdict(list)
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            line = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", raw.lower())
            for m in re.finditer(r"(?<!\w)(?=([^\W\d_]+)\s+([^\W\d_]+)\b)", line):
                first, last = m.groups()
                if len(first) == 3 and len(last) in (8,9,10) and first.startswith("s") and first.endswith("n"):
                    pairs[normalize(first),normalize(last)] += 1
                    sites[normalize(first),normalize(last)].append((path.name,page,first,last))
            for word in re.findall(r"\b[^\W\d_]{8,10}\b", line):
                form = normalize(word)
                words[form] += 1
                if len(locations[form]) < 10:
                    locations[form].append((path.name, page, word))
    print("forms", len(words), sum(words.values()), "pairs", len(pairs), sum(pairs.values()))
    for mask in queries:
        for given in (False,True):
            candidates = words
            if given:
                candidates = Counter()
                for (prefix, word), count in pairs.items():
                    if re.fullmatch(mask[:3].replace("?", "."), prefix):
                        candidates[word] += count
            hits = {w:distance(mask[3:],w) for w in candidates}
            best = min(hits.values())
            winners = sorted(w for w in hits if hits[w] == best)
            print(mask, "prefix" if given else "alone", len(candidates),
                  sum(candidates.values()), best, [(w, candidates[w]) for w in winners])
            if given:
                for (prefix,w), found in sites.items():
                    if w in winners and re.fullmatch(mask[:3].replace("?", "."), prefix):
                        print(found)
            else:
                for w in winners:
                    print(locations[w])


if __name__ == "__main__":
    main([Path(p) for p in sys.argv[1:]])

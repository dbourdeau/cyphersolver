"""Compare the town passage with continuous text in Bernal Díaz, Gutenberg 64945–7."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def corpus(paths):
    assert len(paths) == 3
    for path in paths:
        raw = Path(path).read_text(encoding="utf-8-sig")
        body = raw.split("*** START OF THE PROJECT GUTENBERG EBOOK")[1].split("\n", 1)[1]
        body = body.split("*** END OF THE PROJECT GUTENBERG EBOOK")[0]
        words = re.findall(r"[a-z]+", normalize(body))
        print(Path(path).name, len(words), sha256(" ".join(words).encode()).hexdigest())
        yield words


def main(paths):
    signs = " ".join(row["reviewed_groups"] for row in rows("decipherment.tsv")).split()
    words = rows("word_alignment.tsv")
    literal = "".join(row["working_decode"] for row in rows("decipherment.tsv"))
    assert len(literal) == len(signs) == 606
    for i in range(1, len(signs)):
        if literal[i-1:i+1] in {"sp", "ss"}:
            print(i+1, literal[i-1:i+1], signs[i-1:i+1])
    docs = list(corpus(paths))
    for end in (440, 445):
        masks = {}
        for face in ("179r", "179v"):
            train = [w for w in words if w["from"].startswith(face)
                     and (int(w["last"]) < 417 or int(w["first"]) > 455)
                     and normalize(w["reading"]) not in {"a", "unos", "pueblos", "que", "estan"}]
            masks[face] = pattern_at(signs, sign_evidence(signs, train), 426, end)[0]
        results = {face: Counter() for face in masks}
        counts = []
        for doc in docs:
            count = 0
            for i in range(len(doc)):
                size = 0
                for j in range(i, len(doc)):
                    size += len(doc[j])
                    if size >= end - 425:
                        break
                if size != end - 425:
                    continue
                count += 1
                phrase = "".join(doc[i:j+1])
                for face, mask in masks.items():
                    cost = sum(c != "?" and c != d for c, d in zip(mask, phrase, strict=True))
                    if cost <= 5:
                        results[face][cost, " ".join(doc[i:j+1])] += 1
            counts.append(count)
        print("word windows", counts)
        for face, mask in masks.items():
            print(face, mask, sorted(results[face].items()))
            # Drop even the endpoint restrictions. Keep every window up to four errors.
            relaxed = Counter()
            for doc in docs:
                text = "".join(doc)
                for i in range(len(text) - len(mask) + 1):
                    cost = 0
                    for j, c in enumerate(mask):
                        if c != "?" and c != text[i+j]:
                            cost += 1
                            if cost > 4:
                                break
                    else:
                        relaxed[cost, text[i:i+len(mask)]] += 1
            print("all offsets up to four errors", sorted(relaxed.items()))


if __name__ == "__main__":
    main(sys.argv[1:])

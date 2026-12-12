"""Compare grid runs with the OCR of Groen, second series II, without spelling fixes."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys

from opening_check import allowed, differences, read_tsv


def main(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != "c16cc383181624c39b95bb863a03edffe273e72b1cc38bd75fa722c29b583580":
        raise ValueError("Edition OCR differs from the file checked")
    tokens = re.findall(r"[^\W\d_]+", raw.decode().lower())
    forms = Counter(tokens)
    matches = {}
    samples = read_tsv("frame04-samples.tsv")
    for n, row in enumerate(samples, 1):
        signs = row["signs"].split()
        if len(signs) < 5 or "?" in signs:
            continue
        pattern = re.compile("".join("[" + allowed(t, True) + "]" for t in signs))
        hits = sorted((w, count) for w, count in forms.items()
                      if pattern.fullmatch(w.replace("u", "v")))
        matches[n] = dict(hits)
        if hits:
            print(n, hits)
    for a, b in [(1, 2), (34, 35), (36, 37), (64, 63)]:
        pairs = Counter((x, y) for x, y in zip(tokens, tokens[1:])
                        if x in matches[a] and y in matches[b])
        print("adjacent", a, b, sorted(pairs.items()))
    signs = samples[34]["signs"].split()
    for w in ("gelegentheit", "gelegenheitt", "gelegentheyt", "gelegenkheit"):
        print(w, forms[w], differences(w, signs, True))


if __name__ == "__main__":
    main(Path(sys.argv[1]))

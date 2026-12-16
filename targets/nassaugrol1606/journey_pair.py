"""Search B15 across word breaks with and without the intervening cup."""

from collections import Counter
from hashlib import sha256
import re

from opening_check import DIRECTORY, allowed, read_tsv


def search(path):
    raw = path.read_bytes()
    print(path.name, sha256(raw).hexdigest())
    text = raw.decode().lower().replace("ſ", "s").replace("u", "v")
    tokens = re.findall(r"[^\W\d_]+", text)
    counts = Counter(tokens)
    samples = read_tsv("frame04-samples.tsv")
    left, right = (samples[n - 1]["signs"].split() for n in (19, 22))
    assert (len(left), len(right)) == (7, 12)
    for dots in (True, False):
        def pattern(signs):
            return "".join("[" + allowed(t, dots) + "]" for t in signs)

        a, b = pattern(left), pattern(right)
        print(len(tokens), "dots" if dots else "outlines")
        for part in (a, b):
            rx = re.compile(part)
            print(sorted((w, n) for w, n in counts.items() if rx.fullmatch(w)))
        # Allow any intervening ASCII letter as a check on the cup hypothesis.
        rx = re.compile(a + "([a-z]?)" + b)
        hits = Counter()
        starts = allowed(left[0], dots)
        for i, token in enumerate(tokens):
            if token[0] not in starts:
                continue
            joined = ""
            for j in range(i, min(len(tokens), i + 3)):
                joined += tokens[j]
                if len(joined) > 20:
                    break
                match = rx.fullmatch(joined)
                if match:
                    extra = match[1] or "none"
                    hits[extra, " ".join(tokens[i:j + 1])] += 1
                    print("token", i, "preceded by", tokens[max(0, i-2):i])
        print("intervening letter and words", sorted(hits.items()))


if __name__ == "__main__":
    root = DIRECTORY.parent.parent / "lang" / "corpora"
    for era in ("1470-1610", "1630-1670"):
        search(root / f"de-dta-{era}.txt")

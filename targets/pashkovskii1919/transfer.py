"""Reproduce the contributor's local recto-to-verso comparison, without refitting."""
from collections import Counter
import gzip
from hashlib import sha256
import math
import random
import re
import statistics

import replay


def normalize(s):
    return re.sub("[^а-я]", "", s.lower().translate(str.maketrans("ёйъ", "еиь")))


def windows(tokens, stop=False):
    run = []
    for t in tokens:
        if t.isdecimal() or t == "??":
            run.append(t)
            if len(run) >= 4:
                yield tuple(run[-4:])
        elif stop or t not in ("-", "/"):
            run = []


def test(label, tokens, key, weights, seed=None, stop=False):
    grams = list(windows(tokens, stop))
    active = [(a, b, c, d) for a, b, c, d in grams if {a, b, c, d} <= key.keys()]
    support = sorted(key)
    values = [normalize(key[t]) for t in support]

    def score():
        k = dict(zip(support, values))
        return sum(weights.get(k[a]+k[b]+k[c]+k[d], 0) for a, b, c, d in active) / len(grams)

    observed = score()
    fields = [label, str(sum(t in key for t in tokens)), f"{len(active)}/{len(grams)}", f"{observed:.5f}"]
    if seed is not None:
        rng = random.Random(seed)
        null = []
        for _ in range(9999):
            rng.shuffle(values)
            null.append(score())
        mean, sd = statistics.mean(null), statistics.pstdev(null)
        fields += [f"{mean:.5f}", f"{sd:.5f}", f"{max(null):.5f}", f"{(observed-mean)/sd:.2f}",
                   str(sum(x >= observed for x in null))]
    else:
        fields += ["-"] * 5
    print("\t".join(fields))


if __name__ == "__main__":
    source = replay.HERE.parent / "stomoniakov1921" / "ru_wiki_corpus.txt.gz"
    data = gzip.decompress(source.read_bytes())
    assert sha256(data).hexdigest() == "6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d"
    s = normalize(data.decode("utf-8"))
    freq = Counter(s[i:i+4] for i in range(len(s)-3))
    weights = {g: math.log10(1+10*n) for g, n in freq.items()}

    strict, ext, full = replay.keys()
    recto = [a for pos, a, _ in replay.positions() if pos.startswith("R")]
    verso = [t for label, row in replay.lines() if label.startswith("V") for t in row]
    assert len(recto) == 137 and set(recto) == set(strict) | {"21"}
    assert sum(t.isdecimal() for t in verso) == 100
    assert Counter(t for t in verso if t in ext and t not in strict) == {"08": 2}
    assert sum(t in full and t not in ext for t in verso) == 10
    print("key\tmapped\tquartets\tscore\tmean\tsd\tmax\tz\tge_of_9999")
    test("recto", verso, strict, weights, 4809617)
    test("stop at dividers", verso, strict, weights, 4809618, stop=True)
    test("with predictions", verso, ext, weights, 4809619)
    second = iter(b for pos, a, b in replay.positions() if pos.startswith("V"))
    other = [next(second) if t.isdecimal() else t for t in verso]
    test("second transcription", other, strict, weights, 9617)
    test("disagreements masked", [a if a == b else "??" for a, b in zip(verso, other)], strict, weights, 9617)
    controls = replay.table("controls.tsv")
    for name in list(controls[0])[1:]:
        control = {r["pair"]: r[name].rstrip("?") for r in controls if r[name] != "."}
        test(name, verso, control, weights)

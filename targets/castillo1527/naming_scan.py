"""Find a naming clause anywhere in the independent verso transcription."""
import argparse
from hashlib import sha256
from pathlib import Path
from place_check import place_names

from capacity_check import normalize, sign_evidence
from replay import HERE, rows


def verso():
    lines = (HERE / "verso_collation/reader.tsv").read_text().splitlines()
    raw = [g for line in lines for g in line.split()[1:] if g != "/"]
    assert len(raw) == 241
    return [None] * 365 + raw


def fit(signs, at, text, key):
    if at + len(text) - 1 > len(signs):
        return None
    out = key.copy()
    for j, c in enumerate(text, at - 1):
        if out.setdefault(signs[j], c) != c:
            return None
    return out


def scan(signs, names, key, link=True):
    prefix = "quesellaman"
    starts, hits = [], []
    for start in range(366, len(signs) - len(prefix) + 2):
        lead = fit(signs, start, prefix, key)
        if lead is None:
            continue
        starts.append(start)
        a = start + len(prefix)
        for first in names:
            between = a + len(first)
            for join in ("e", "i"):
                middle = fit(signs, a, first + join, lead if link else key)
                if middle is None:
                    continue
                for second in names:
                    if second == first:
                        continue
                    end = between + len(second)
                    last = fit(signs, between + 1, second, middle)
                    if last is None:
                        continue
                    hits.append((start, first, join, second, end,
                                 max(n for n in range(10)
                                     if fit(signs, end + 1, "esabiendo"[:n], last) is not None)))
    return starts, hits


def main(path, volumes):
    if sha256(path.read_bytes()).hexdigest() != "e48c9621e3fd7b1e4a8a5bb2596aac90c24b77be97ea86bab8f2a3efaa0d77aa":
        raise ValueError("Use the pinned entry-meta.csv in NOTES.md")
    names, signs = sorted(place_names(path, volumes)), verso()
    train = [w for w in rows("word_alignment.tsv") if w["status"] == "read"
             and 366 <= int(w["first"]) and (int(w["last"]) < 417 or int(w["first"]) > 539)]
    ev = sign_evidence(signs, train)
    key = {g: next(iter(v)) for g, v in ev.items() if len(v) == 1}
    print(len(names), "names", len(train), "training words", len(key), "values")
    for drop, link in [(None, True), ("3", True), ("wedge", True), (None, False)]:
        k = {g: c for g, c in key.items() if g != drop}
        starts, hits = scan(signs, names, k, link)
        print("omit", drop, "reuse prefix", link, "starts", starts, "pairs", len(hits))
        print("with 0..9 suffix letters", [sum(h[-1] >= n for h in hits) for n in range(10)])
        if link and drop in (None, "3"):
            print("surviving three letters", [h for h in hits if h[-1] >= 3][:10])
            kept = [h for h in hits if h[-1] == 9]
            if drop is None:
                base = kept
            else:
                assert kept == base
            print("with full suffix", kept)
        else:
            print("distinct first and second after suffix check",
                  *(len({h[j] for h in hits if h[-1] == 9}) for j in (1, 3)))
    print("Single training word exclusions changing the result with full suffix:")
    for omit in train:
        evidence = sign_evidence(signs, [w for w in train if w != omit])
        reduced = {g: next(iter(v)) for g, v in evidence.items() if len(v) == 1}
        starts, hits = scan(signs, names, reduced)
        kept = [h for h in hits if h[-1] == 9]
        if kept != base:
            print(omit["first"], omit["reading"], starts, len(kept),
                  len({h[1] for h in kept}), sorted({h[3] for h in kept})[:10], kept[:6])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path)
    parser.add_argument("--volumes", nargs=5, type=Path)
    args = parser.parse_args()
    main(args.index, args.volumes)

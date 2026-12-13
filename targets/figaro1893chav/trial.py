"""Repeat the failed June test, then check the later rule within its chosen family."""
from itertools import combinations
from string import ascii_lowercase
import gzip
import json
import random
from replay import ROOT, key, groups, read

frozen = key("frozen.tsv")
lexicon = json.loads(gzip.decompress((ROOT.parents[1] / "lang/lexicons/fr.json.gz").read_bytes()))
june = groups("6006")


def decode(table):
    return ["".join(table.get(c, "?") for c in word) for word in june]


def score(table):
    return sum(word in lexicon for word in decode(table))


if __name__ == "__main__":
    assert read("first-copy.txt").replace("1^mcs", "l^mcs") == read("6005_transcription.txt").replace("⟦", "").replace("⟧", "")
    print("Frozen", *decode(frozen))
    observed = score(frozen)
    rng = random.Random(20261212 + 6006)
    values = list(frozen.values())
    wins = 0
    for _ in range(10000):
        rng.shuffle(values)
        wins += score(dict(zip(frozen, values))) >= observed
    print("Exact", observed, "of", len(june), "as good or better", wins, "of 10000")
    assert (observed, wins) == (2, 5332)
    letters = {c: v for c, v in frozen.items() if c.isalpha()}
    assert len(letters) == 13
    matches = []
    for total, omit in enumerate(combinations(ascii_lowercase, 4), 1):
        a = "".join(c for c in ascii_lowercase if c not in omit)
        table = dict(zip(a, a[:11][::-1] + a[11:][::-1]))
        if letters.items() <= table.items():
            matches.append("".join(omit))
            assert table.items() <= key("key.tsv").items()
    for doc in ("6005", "6006"):
        plain = ["".join(key("key.tsv")[c] for c in word) for word in groups(doc)]
        print(doc, " ".join(plain))
        expected = ("sante revi vite taime pl q jam tou pen veux bais care" if doc == "6005"
                    else "com som eloij pej s ces a biej dou bai")
        assert " ".join(plain) == expected
    print("Later rule", len(letters), "letters,", total, "choices,", matches)
    assert matches == ["jkwy"]

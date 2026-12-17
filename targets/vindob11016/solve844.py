"""Recover the PERF 844 key from the selected groups in SOLUTION.md."""

from collections import Counter, defaultdict
from math import factorial, prod
from functools import lru_cache
from pathlib import Path
from tempfile import gettempdir
from hashlib import sha256
import re

abc = " ابتثجحخدذرزسشصضطظعغفقكلمنهوي"

url = "https://raw.githubusercontent.com/OpenITI/0325AH/master/data/0310Tabari/0310Tabari.Tarikh/0310Tabari.Tarikh.Shamela0009783BK1-ara1.mARkdown"


def normalize(text):
    text = text.split("#META#Header#End#")[-1]
    text = text.translate(str.maketrans("أإآٱؤئىة", "ااااوييه", "ـءًٌٍَُِّْٰ"))
    return re.findall("[" + abc[1:] + "]+", text)


def history():
    cache = Path(gettempdir()) / "perf844-Tabari-Shamela0009783BK1.txt"
    if not cache.exists():
        from urllib.request import urlopen

        with urlopen(url, timeout=90) as response:
            cache.write_bytes(response.read())
    raw = cache.read_bytes()
    if (
        sha256(raw).hexdigest()
        != "bcf92c29492a25317b64b3af7df00e498a3d6e5fefadff490c01c6e7690c92fd"
    ):
        raise ValueError("Check the edition of al-Tabari before comparing counts")
    return normalize(raw.decode("utf8"))


def shape(w):
    ids = {}
    return tuple(ids.setdefault(c, len(ids)) for c in w)


def extend(k, c, w):
    new = k.copy()
    for x, y in zip(c, w, strict=True):
        if x in new:
            if y != new[x]:
                return
        elif y in new.values():
            return
        else:
            new[x] = y
    return new


def show(k, c):
    return "".join(x if x in " |" else k.get(x, "?") for x in c)


def run(words, codes, verbose=True):
    index = defaultdict(list)
    for w in sorted(set(words)):
        if 2 <= len(w) <= 7:
            index[shape(w)].append(w)
    keys = [{}]
    for c in codes:
        choices = index[shape(c)]
        shared = tuple(i for i, x in enumerate(c) if x in keys[0])
        look = defaultdict(list)
        for w in choices:
            look[tuple(w[i] for i in shared)].append(w)
        keys = [
            q
            for k in keys
            for w in look[tuple(k[c[i]] for i in shared)]
            if (q := extend(k, c, w))
        ]
        if verbose:
            print(c, len(keys), len({show(k, c) for k in keys}), flush=True)
        if not keys:
            break
    return keys


def rankkey(k, groups, freq):
    return prod(freq[show(k, c)] for c in groups)


def pools(words):
    return tuple(
        "".join(sorted(s))
        for s in (
            "".join(w[0] for w in words),
            "".join(w[1:-1] for w in words),
            "".join(w[-1] for w in words),
        )
    )


def ways(s):
    return factorial(len(s)) // prod(factorial(n) for n in Counter(s).values())


def test(words, freq):
    orig = pools(words)
    total = prod(map(ways, orig))
    lengths = list(map(len, words))
    print(
        "Test words",
        words,
        "lengths",
        lengths,
        "pool sizes",
        list(map(ways, orig)),
        "total",
        total,
    )
    goal = prod(freq[w] for w in words)
    choices = {n: [] for n in lengths}
    for w in freq:
        if (
            len(w) in choices
            and w[0] in orig[0]
            and w[-1] in orig[2]
            and all(c in orig[1] for c in w[1:-1])
        ):
            choices[len(w)].append(w)

    @lru_cache(None)
    def sub(s, t):
        for a in t:
            if a not in s:
                return None
            s = s.replace(a, "", 1)
        return s

    def search(i, remain, prev, score):
        if i == len(words):
            yield score, prev
            return
        a, b, c = remain
        for w in choices[lengths[i]]:
            if w[0] not in a or w[-1] not in c:
                continue
            inside = sub(b, w[1:-1])
            if inside is None:
                continue
            yield from search(
                i + 1,
                (sub(a, w[0]), inside, sub(c, w[-1])),
                prev + [w],
                score * freq[w],
            )

    matches = sorted(search(0, orig, [], 1), reverse=True)
    assert (goal, words) in matches and all(pools(a) == orig for _, a in matches)
    print(
        "all words attested",
        len(matches),
        "as frequent among these",
        sum(s >= goal for s, _ in matches),
        "actual",
        goal,
    )
    print("top", matches[:5])
    return total, len(matches)


def main():
    rows = (
        Path(__file__).with_name("tr").joinpath("selected.txt").read_text().splitlines()
    )
    upper, lower = [], []
    for row in rows:
        number, *signs = row.split()
        (upper if int(number) < 8 else lower).append("".join(signs))
    f = Counter(history())
    print("Corpus tokens", sum(f.values()))
    # Reorder to keep intermediate key counts down.
    order = [upper[i] for i in [2, 1, 4, 3, 5, 0, 7, 6]]
    u = run(f, order, False)
    l = run(f, lower, False)

    def best(keys, train, target):
        key = max(keys, key=lambda k: rankkey(k, train, f))
        print(len(keys), "keys", len(key), "labels", show(key, " ".join(train)))
        test([show(key, c) for c in target if set(c) <= key.keys()], f)
        return key

    a = best(u, upper, lower)
    b = best(l, lower, upper)
    shared = sorted(set(a) & set(b))
    print("Agreement", [(x, a[x], b[x]) for x in shared])

    def signature(k):
        return tuple(k[x] for x in shared)

    index = defaultdict(list)
    for q in l:
        index[signature(q)].append(q)
    both = [
        k | q
        for k in u
        for q in index.get(signature(k), ())
        if len(set((k | q).values())) == len(k | q)
    ]
    print("Joint", len(both))
    groups = upper + lower
    both.sort(key=lambda k: rankkey(k, groups, f), reverse=True)
    for k in both:
        print(show(k, " ".join(groups)))
    winner = both[0]
    print("Values", {x: sorted({k[x] for k in both}) for x in sorted(winner)})
    for keys, train in [(u, upper), (l, lower)]:
        score = rankkey(winner, train, f)
        print("Rank", 1 + sum(rankkey(k, train, f) > score for k in keys))


if __name__ == "__main__":
    main()

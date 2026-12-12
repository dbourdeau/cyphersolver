"""Recheck KS 24 p. 141 n. 2 and test short literal repetitions, Python 3."""

from hashlib import sha256
from itertools import product, permutations
from math import factorial
from pathlib import Path
from unicodedata import normalize


def letters(text):
    return "".join(c for c in normalize("NFD", text.lower()) if "a" <= c <= "z")


def repeats(stream, groups, side, width, descending):
    # Every possible division of an adjacent prefix or suffix. All nine
    # units must be nonempty and their dictionary order must fit the numbers.
    order = sorted(range(len(groups)), key=groups.__getitem__, reverse=descending)
    for sizes in product(range(1, width + 1), repeat=len(groups)):
        n = sum(sizes)
        if n > len(stream):
            continue
        pos = 0 if side == "right" else len(stream) - n
        units = []
        for k in sizes:
            units.append(stream[pos : pos + k])
            pos += k
        if all(units[a] < units[b] for a, b in zip(order, order[1:])):
            yield units


def within_words(words, groups, side, descending, allow_equal):
    """Work outwards from the junction. Never cross a space inside a unit."""
    left = side == "left"
    codes = groups[::-1] if left else groups

    def walk(todo, prev):
        if len(prev) == len(codes):
            yield prev[::-1] if left else prev
            return
        if not todo:
            return
        word = todo[0]
        code = codes[len(prev)]
        for n in range(1, len(word) + 1):
            unit = word[-n:] if left else word[:n]
            rest = word[:-n] if left else word[n:]
            if all(
                (unit == other and allow_equal)
                or (unit != other and ((unit < other) == ((code < old) ^ descending)))
                for other, old in zip(prev, codes)
            ):
                yield from walk(([rest] if rest else []) + todo[1:], prev + [unit])

    yield from walk(words[::-1] if left else words, [])


def possible_orders(words, side, count):
    """Independently enumerate cuts and all ascending rank orders including ties."""

    def cuts(seq, k):
        if not k:
            yield []
        elif seq:
            w = seq[0]
            for i in range(1, len(w) + 1):
                for tail in cuts(([w[i:]] if i < len(w) else []) + seq[1:], k - 1):
                    yield [w[:i]] + tail

    if side == "left":
        words = [w[::-1] for w in words[::-1]]
    for units in cuts(words, count):
        if side == "left":
            units = [u[::-1] for u in units[::-1]]
        blocks = [
            [i for i, x in enumerate(units) if x == u] for u in sorted(set(units))
        ]
        for perm in product(*(permutations(b) for b in blocks)):
            yield tuple(i for b in perm for i in b), units


def main():
    text = " ".join(Path(__file__).with_name("figures.txt").read_text().split())
    digest = sha256(text.encode()).hexdigest()
    assert digest == "42d0bfcf3c519bab34a6d4c95ef66c6da8299f93a66bdcb9255a82c27d6a2fa8"
    codes = list(map(int, text.split()))
    print("groups", len(codes), "distinct", len(set(codes)), "sha256", digest)
    # Positive control: ascending code assignment to the distinct units.
    control = ["le", "roy", "don", "ne", "sa", "pa", "role", "au", "duc"]
    key = [sorted(control).index(u) + 101 for u in control]
    for side in ("left", "right"):
        stream = "".join(control)
        stream = "xx" + stream if side == "left" else stream + "xx"
        for descending in (False, True):
            test = [210 - x for x in key] if descending else key
            assert control in repeats(stream, test, side, 4, descending)
            assert control in within_words(
                ["le", "roy", "donne", "sa", "parole", "au", "duc"],
                test,
                side,
                descending,
                False,
            )
    seen = set()
    for side, context in [
        ("left", "Pr. d’Orange, elle souhaittoit en échange et espéroit mesme que"),
        ("right", "dans l’affaire de Duc de Holst. Gottorff on ne prendroit pas"),
    ]:
        stream = letters(context)
        assert len(stream) >= 4 * len(codes)
        adjacent = stream[-9:] if side == "left" else stream[:9]
        print(side, adjacent, len(set(adjacent)), "distinct letters")
        for descending in (False, True):
            words = [letters(w) for w in context.split()]
            order = tuple(
                sorted(range(len(codes)), key=codes.__getitem__, reverse=descending)
            )
            expected = []
            for perm, units in possible_orders(words, side, len(codes)):
                seen.add(perm[::-1] if descending else perm)
                if perm == order:
                    expected.append(units)
            for allow_equal in (False, True):
                hits = list(within_words(words, codes, side, descending, allow_equal))
                assert sorted(hits) == sorted(
                    u for u in expected if allow_equal or len(set(u)) == len(u)
                )
                print(
                    side,
                    "descending",
                    descending,
                    "allow ties",
                    allow_equal,
                    "within words",
                    len(hits),
                    hits[:2],
                )
            matches = list(repeats(stream, codes, side, 4, descending))
            print(
                side,
                "descending" if descending else "ascending",
                len(matches),
                matches,
            )

    print(
        "Either side, either direction, ties allowed:",
        len(seen),
        "of",
        factorial(len(codes)),
        "orders",
    )


if __name__ == "__main__":
    main()

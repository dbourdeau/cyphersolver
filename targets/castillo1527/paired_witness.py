"""Ask what the recto reveals using only repeated, paired verso witnesses."""

import re
from calendar import monthrange
from collections import defaultdict
from itertools import chain

from calendar_check import DAYS, MONTHS
from candidate_check import number_spellings
from capacity_check import normalize
from replay import HERE, rows


def paired(column):
    lines = rows("decipherment.tsv")
    front = [
        g
        for r in lines
        if r["folio_line"].startswith("179r.")
        for g in r[column].replace("?", "").split()
    ]
    back = [
        r[column].replace("?", "").split()
        for r in lines
        if r["folio_line"].startswith("179v.")
    ]
    other = []
    for i, line in enumerate(
        (HERE / "verso_collation/reader.tsv").read_text().splitlines(), 1
    ):
        n, *codes = line.split()
        assert int(n) == i
        other.append([g for g in codes if g not in {":", "/"}])
    assert list(map(len, back)) == list(map(len, other))
    labels = defaultdict(set)
    inverse = defaultdict(set)
    for x, y in zip(chain.from_iterable(back), chain.from_iterable(other), strict=True):
        labels[x].add(y)
        inverse[y.rstrip("?")].add(x)
    evidence = defaultdict(lambda: defaultdict(set))
    signs = front + list(chain.from_iterable(back))
    for w in rows("word_alignment.tsv"):
        a, b = int(w["first"]), int(w["last"])
        if a <= len(front) or w["status"] != "read":
            continue
        word = normalize(w["reading"])
        for sign, ch in zip(signs[a - 1 : b], word, strict=True):
            evidence[sign][ch].add(word)
    key = {}
    for sign, d in evidence.items():
        if len(d) != 1 or len(labels[sign]) != 1:
            continue
        code = next(iter(labels[sign]))
        if "?" in code or inverse[code] != {sign}:
            continue
        letter, words = next(iter(d.items()))
        if len(words) >= 2:
            key[sign] = letter
            print(sign, code, letter, *sorted(words))
    return front, key


def forms():
    for m, months in enumerate(MONTHS, 1):
        for d, days in enumerate(DAYS[: monthrange(1527, m)[1]], 1):
            for text in sorted(
                {
                    normalize("en" + x + "de" + y).replace(" ", "")
                    for x in days
                    for y in months
                }
            ):
                yield (m, d), text


def prices():
    hundreds = "ciento dozientos trezientos quatrocientos quinientos seyscientos setecientos ochocientos nouecientos"
    for n, hundred in enumerate(hundreds.split(), 1):
        for rest, suffix in {0: "", **number_spellings("un")}.items():
            phrase = hundred + ("e" + suffix if rest else "") + "pesosdeoro"
            yield 100 * n + rest, normalize(phrase.replace(" ", ""))


def scan(mask, candidates):
    hits = defaultdict(set)
    for label, text in candidates:
        pattern = "(?=" + "".join(f"[{ch}?]" for ch in text) + ")"
        for match in re.finditer(pattern, mask):
            hits[match.start() + 1].add(label)
    return {i: sorted(hits[i]) for i in sorted(hits)}


def near_prices(front, key, limit=2):
    """All extra matches obtainable by withdrawing up to limit entire sign classes."""
    results = defaultdict(list)
    for amount, text in prices():
        for start in range(len(front) - len(text) + 1):
            drop = set()
            for j, ch in enumerate(text, start):
                s = front[j]
                if s in key and key[s] != ch:
                    drop.add(s)
                    if len(drop) > limit:
                        break
            else:
                results[tuple(sorted(drop))].append((start + 1, amount))
    for drop, extra in sorted(results.items(), key=lambda x: (len(x[0]), x[0])):
        print("withdraw", drop, len(extra), extra[:12])


def main():
    for column in ["cipher_groups", "reviewed_groups"]:
        print(column)
        front, key = paired(column)
        mask = "".join(key.get(s, "?") for s in front)
        print(len(key), "labels", len(mask) - mask.count("?"), "known positions")
        for a, b in [(60, 73), (145, 155), (186, 204), (205, 231)]:
            print(a, b, mask[a - 1 : b])
        for name, candidates in [("date", forms()), ("price", prices())]:
            hits = scan(mask, candidates)
            print(name, len(hits), sum(map(len, hits.values())), hits)
        for suffix in ("deoro", "pesosdeoro"):
            hits = scan(mask, ((n, t.removesuffix(suffix)) for n, t in prices()))
            print(
                "without",
                suffix,
                len(hits),
                sum(map(len, hits.values())),
                hits.get(205),
            )
        trial = dict(prices())[530]
        omissions = scan(
            mask, ((i + 1, trial[:i] + trial[i + 1 :]) for i in range(len(trial)))
        )
        print("530 with one omitted letter, starts and omission indices", omissions)
        near_prices(front, key)


if __name__ == "__main__":
    main()

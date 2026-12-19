"""Exploratory concordance, not a reading or a language identifier.

Use a local copy of Uppsala University's Scandinavian Runic-text Database
(http://www.nordiska.uu.se/forskn/samnord.htm), SRD2014, RUNTEXTX.
The file is neither distributed nor altered. See NOTES.md for scope and caveats.
"""
from collections import defaultdict, Counter
from hashlib import sha256
from itertools import product, permutations
from pathlib import Path
import re
import sys
from zipfile import ZipFile

from replay import CODE, KEY, HERE, choices, counted, encode, groups, pair

sys.path.insert(0, str(HERE.parents[1]))
from lang import lm

DIGEST = "19b982cebdf035846053bb3c4e7e10aa4276b6d89aa9edd5f45d2f07d6fc7598"


def corpus(path):
    with ZipFile(path) as archive:
        raw = archive.read("RUNTEXTX")
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("Different RUNTEXTX edition. See NOTES.md.")
    records = {}
    for line in raw.decode("utf-8-sig").splitlines():
        m = re.fullmatch(r"N (\S+) M (.*)", line)
        if m and m[1] != "B287":
            assert m[1] not in records
            records[m[1]] = m[2].split()
    assert len(records) == 1330
    return records


def concordance(records):
    # A match consumes one or more WHOLE fields. Do not bridge breaks
    # still marked in RUNTEXTX. RUNTEXT can have additional separators.
    index = defaultdict(list)
    for ref, text in records.items():
        for i in range(len(text)):
            flat = ""
            for j in range(i, len(text)):
                if not text[j].isalpha():
                    break
                flat += text[j]
                if len(flat) > 10:
                    break
                index[flat].append((ref, " ".join(text[i:j+1])))
    return index


def inside(records, options):
    """Sensitivity to the whole-field requirement. Allow overlapping matches."""
    counts = Counter()
    for row in records.values():
        line = "".join(x if x.isalpha() else " " for x in row)
        for w in options:
            counts[w] += sum(1 for _ in re.finditer(f"(?={w})", line))
    print("  substring counts", dict(sorted((+counts).items())))


def model(records):
    # Project engine with the actual rune inventory, including þ. No
    # modern-language fallback and no changes to the common registries.
    # Single words only, with two boundary symbols for a trigram context.
    words = [w for row in records.values() for w in row if set(w) <= CODE.keys()]
    print("Model tokens and types", len(words), len(set(words)))
    return lm.DenseLM.build("  " + "  ".join(words) + "  ", 3, " " + "".join(CODE))


def strings(slots):
    return {"".join(word) for word in product(*slots)}


def distance(a, b):
    """Minimum number of unit changes in the two counts, fixed positions."""
    assert len(a) == len(b)
    return sum(abs(x-y) for u, v in zip(a, b) for x, y in zip(CODE[u], CODE[v]))


def near(s):
    return {s[:j] + c + s[j+1:] for j, v in enumerate(s) for c in CODE
            if distance(v, c) == 1}


def star(arms, opposite):
    # Rotate the starting point and vary the direction, never reorder
    # arbitrary rays or invert just one rune.
    readings = set()
    for start, step in product(range(8), (-1, 1)):
        a = [arms[(start+step*j) % 8] for j in range(8)]
        pairs = list(zip(a[:4], a[4:]) if opposite else zip(a[::2], a[1::2]))
        if all(p in KEY for p in pairs):
            readings.add("".join(KEY[p] for p in pairs))
    return readings


def compound(signs):
    # Keep the three figures in order. Interchange inner and outer, allow
    # the damaged first cheek, both counts of the inner middle contour,
    # and either no rune or a completion of the lower contour.
    first, middle, last = (s.split(":")[1].split(",") for s in signs)
    assert first == ["2/3+?", "2/4"] and last == ["2/2", "2/4"]
    assert middle == ["1/1", "3/2", "1/4~3/6", "?/1"]
    options = set()
    for x, y, z in product("ia", "lk", ("", "t", "h", "f")):
        for a, b, c in product(permutations(x+"a"), permutations("u"+y), ("na", "an")):
            options.add("".join(a) + "t" + "".join(b) + z + c)
    return options


def masked(word, lost):
    slots = []
    for i, sign in enumerate(encode(word, "col")):
        a, b = pair(sign)
        mask = lost.get(i, str(a))
        slots.append(choices(f"col:{mask}/{b}"))
    return strings(slots)


def rank(m, options):
    return sorted(options, key=lambda w: (-m.score("  " + w + " "), w))


def report(tag, options, index, m=None):
    hits = {w: index[w] for w in sorted(options) if w in index}
    print(tag, len(options), "options | concordance",
          {k: len(v) for k, v in hits.items()})
    for w, examples in hits.items():
        print(" ", w, "by division", dict(Counter(text for _, text in examples)),
              "first sigla", ", ".join("N " + k for k, _ in examples[:5]))
    if m:
        ranked = rank(m, options)
        print("  exploratory trigram order", ranked[:3],
              "hit ranks", {w: ranked.index(w)+1 for w in hits})
    return hits


def reorder(word, perm):
    return "".join(word[i] for i in perm)


def common_orders(words, lexicon, first=None):
    """One position order for both signs. The damaged first sign is a check."""
    n = len(words[0])
    assert all(len(w) == n for w in words)
    hits = {}
    for p in permutations(range(n)):
        pair_out = tuple(reorder(w, p) for w in words)
        if all(w in lexicon for w in pair_out):
            name = "".join(str(i+1) for i in p)
            hits[name] = pair_out
            if first:
                pattern = reorder(first, p)
                print("  b10.1 under", name, pattern,
                      sorted(w for w in lexicon if re.fullmatch(pattern, w)))
    print("Common order", words, "=>", hits)
    return hits


def bind_test(trans, index):
    # Same lengths, same swap. These two examples were chosen in corpus.
    lexicon = {w for w, examples in index.items() if any(t == w for _, t in examples)}
    original = ("olafr", "runar")
    control = [reorder(w, [2, 1, 0, 3, 4]) for w in original]
    assert common_orders(control, lexicon) == {"32145": original}
    assert trans["b10"] == ["bind:??a?nr", "bind:r?oþ?þ?r", "bind:roþe?r"]
    # Accept provisional letters for this test only. Liestøl already
    # suggested Þórðr. The order search is explicitly post hoc.
    report("b10 in printed order", {"roþþr", "robr", "roþer"}, index)
    hits = common_orders(["roþþr", "roþer"], lexicon, "..anr")
    for x, y in sorted(set(hits.values())):
        report("b10 pair", {x, y}, index)
        refs = [{ref for ref, text in index[w] if text == w} for w in (x, y)]
        print("  both spellings in", sorted(refs[0] & refs[1]))
    common_orders(["roþþr", "roþir"], lexicon)  # hypothetical undotted i
    common_orders(["robr", "roþr"], lexicon)  # b and no separate dotted stave
    common_orders(["robr"], lexicon)


def main(path):
    print("Scandinavian Runic-text Database · http://www.nordiska.uu.se/forskn/samnord.htm")
    records = corpus(path)
    index = concordance(records)
    print("Norwegian M records excluding B287", len(records))
    m = model(records)
    # Construct same-length examples with known values and equivalent
    # damage. NOT independent of the corpus. Never reward a forced choice.
    print("Reconstruction controls (diagnostic only)")
    for name, word, lost in [("b4", "runar", {0: "?", 1: "?", 2: "1~2?"}),
                             ("b6", "olafr", dict.fromkeys(range(5), "?")),
                             ("b7", "sinu", {0: "?", 1: "?"})]:
        alternatives = masked(word, lost)
        found = report(name + " control", alternatives, index, m)
        assert word in found
        print("  expected", word, "unique in lookup", len(found) == 1,
              "ranked first", rank(m, alternatives)[0] == word)
    # With one unlocated erroneous count the same observed four signs
    # can be made from two different strings. A single answer loses one.
    a = encode("arni", "fish")
    b = encode("aria", "fish")
    a[2] = "fish:2/3"  # add a right stroke
    b[3] = "fish:2/3"  # lose a right stroke
    assert a == b
    observed = "".join(KEY[pair(s)] for s in a)
    assert {"arni", "aria"} <= near(observed)
    print("Collision control", a, "from arni and aria")
    trans = groups()
    words = {}
    for g in ("a1", "b2", "b9"):
        counts = [pair(s) for s in trans[g]]
        words[g] = "".join(KEY[p] for p in counts)
        print(g, counts, words[g], "axis swap", "".join(KEY.get(p[::-1], "-") for p in counts))
    for g in ("a1", "b9"):
        w = words[g]
        report(g + " exact", {w}, index)
        inside(records, {w})
        report(g + " reversed", {w[::-1]}, index)
        report(g + " one unit", near(w), index, m)
        print("  count costs", {s: distance(w, s) for s in ("arii", "arai", "arni", "aria")})
    report("Secondary dotted-i test and name parallels", {"arie", "arne", "ari"}, index)
    arms = [int(x) for x in trans["a2"][0].split(":")[1].split(",")]
    for opposite in (True, False):
        options = star(arms, opposite)
        print("  a2", sorted(options))
        report("a2 " + ("opposite" if opposite else "adjacent"), options, index)
        shifted = arms.copy()
        shifted[1] += 1
        shifted[2] -= 1
        report("a2 shift E to NE", star(shifted, opposite), index)
    components = compound(trans["a3"])
    report("a3 components", components, index)
    report("a3 with l/m exchanged", {s.replace("l", "m") for s in components}, index)
    report("a3 three-letter comparison", {"aoa"}, index)
    for g in ("b4", "b6", "b7"):
        tokens = [s for s in trans[g] if counted(s)]
        opts = strings([choices(s) for s in tokens])
        report(g, opts, index, m)
        inside(records, opts)
        report(g + " with l/m exchanged", {s.translate(str.maketrans("lm", "ml"))
                                           for s in opts}, index)
        # Sensitivity to treating the upper marks as lower bounds where
        # the count is doubtful, still respecting the observed rows.
        four_plus = [c for (_, pos), c in KEY.items() if pos >= 4]
        if g == "b4":
            report(g + " widened", strings([four_plus] + [choices(s) for s in tokens[1:]]), index)
        if g == "b6":
            # Two surviving punctures could be separated by losses.
            # Widen one or both uncertain positions to 2 through 5.
            alt = [choices(s) for s in tokens]
            alt[1] = alt[2] = [c for (r, p), c in KEY.items() if 2 <= p <= 5]
            report(g + " widened", strings(alt), index)
        if g == "b7":
            report(g + " widened", strings([four_plus, four_plus, "fuþork", "r"]), index)
    # Other possible alphabetic and same-stave portions, no concatenation.
    report("b5", {"rg"}, index)
    report("b6 prefix, no added a", {"rþþu", "bþþu"}, index)
    report("b6 formula comparison", {"raþþurunar", "raþrunar", "ratrunar"}, index)
    report("b7 one lost rune after first", strings(["lao", CODE, "lao", "f", "r"]), index)
    report("b8 intact and two variable staves",
           strings(["r", "a", "u", CODE, CODE, "u", "a", "l", "g"]), index)
    bind_test(trans, index)


if __name__ == "__main__":
    main(Path(sys.argv[1]))

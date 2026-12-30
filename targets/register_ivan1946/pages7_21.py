"""Pages 7-21 of register_ivan1946: decodes pages7_21.tsv again, compares with its key_output column,
counts entries by fit, and tests the 6-step key against the older 8-step key on letters in 9th place or later.
Run: python targets/register_ivan1946/pages7_21.py"""
import collections, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
A = "абвгґдеєжзиіїйклмнопрстуфхцчшщюяь"
I = {c: i for i, c in enumerate(A)}
K6, K8 = [2, 3, 4, 1, 2, 3], [2, 3, 4, 1, 2, 3, 2, 3]


def dec(w, k):
    o, i = "", 0
    for c in w.lower():
        if c in I:
            o += A[(I[c] - k[i % len(k)]) % 33]
            i += 1
        elif c == "?":
            o += "?"
            i += 1
    return o


def count_entries(s):
    return len([x for x in s.split(",") if x.strip()])


T = [
    l.rstrip("\n").split("\t")
    for l in open(os.path.join(HERE, "pages7_21.tsv"), encoding="utf-8")
    if l[0] != "#"
][1:]
low = lambda s: re.sub(r"[^а-яіїєґ?]", "", s.lower())
fit, hit, n = collections.Counter(), [0, 0], 0
for typed, out, place, f, e in T:
    assert "".join(dec(w, K6) for w in re.split(r"[ \-]", typed)) == low(out), (typed, out)
    fit[f] += count_entries(e)
    w, p = typed.split()[0], low(place.split()[0]) if place else ""
    if "?" in typed or len(p) < 9:
        continue
    a, b = dec(w, K6), dec(w, K8)
    for i in range(8, min(len(a), len(p))):
        n += 1
        hit[0] += a[i] == p[i]
        hit[1] += b[i] == p[i]
tot = sum(fit.values())
print(len(T), "words,", tot, "entries:", dict(fit), f"exact {fit['exact']}/{tot} = {100*fit['exact']/tot:.1f}%")
print(f"letters in ninth place or later: {n}; six steps fit {hit[0]}, eight steps fit {hit[1]}")

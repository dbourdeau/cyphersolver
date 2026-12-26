#!/usr/bin/env python3
"""Second key to the Chinese legations' code B from two printed telegrams (see README.md).

Holds no ciphertext and none of George Lasry's values. Give it two files:
  units.json       the 13 telegrams cut into groups, attached to issue #3885
                   (George Lasry's transcription, The WWI Cipher Repository)
  site_values.tsv  his published values, "group<TAB>character", from
                   https://www.ww1ciphers.com/code/chinese-secret-code-b
Usage: python3 second_key.py units.json site_values.tsv
Standard library only. This is the descriptive rerun, not the hashed measurement.
"""
import collections, json, pathlib, random, sys

HERE = pathlib.Path(__file__).parent


def align(groups, text, known):
    """Global alignment: +3 known value agrees, -2 disagrees, 0 unknown group, -1 gap."""
    n, m = len(groups), len(text)
    s = [[-j for j in range(m + 1)]] + [[-i] + [0] * m for i in range(1, n + 1)]
    back = [[2] * (m + 1)] + [[1] + [0] * m for _ in range(n)]
    for i in range(1, n + 1):
        v = known.get(groups[i - 1])
        for j in range(1, m + 1):
            d = s[i-1][j-1] + (0 if v is None else 3 if v == text[j-1] else -2)
            a, b = s[i-1][j] - 1, s[i][j-1] - 1
            s[i][j] = max(d, a, b)
            back[i][j] = 0 if d >= a and d >= b else 1 if a >= b else 2
    i, j, pairs = n, m, []
    while i or j:
        k = back[i][j]
        if i and j and k == 0:
            pairs.append((groups[i-1], text[j-1])); i -= 1; j -= 1
        elif i and (j == 0 or k == 1):
            i -= 1
        else:
            j -= 1
    return pairs[::-1]


def derive(pairs, known):
    """Majority character of each new group; ties are left out."""
    seen = collections.defaultdict(collections.Counter)
    for g, ch in pairs:
        if g not in known:
            seen[g][ch] += 1
    key = {}
    for g, c in seen.items():
        top = c.most_common(2)
        if len(top) == 1 or top[0][1] > top[1][1]:
            key[g] = (top[0][0], sum(c.values()), top[0][1])
    return key


def hits(groups, text, key):
    row = [0] * (len(text) + 1)
    for g in groups:
        ch, new = key.get(g), [0]
        for j, t in enumerate(text, 1):
            new.append(max(row[j], new[-1], row[j-1] + (ch == t)))
        row = new
    return row[-1]


units = json.load(open(sys.argv[1], encoding="utf-8"))
site = dict(l.rstrip("\n").split("\t")[:2] for l in open(sys.argv[2], encoding="utf-8") if l[:4].isdigit())
april, may = units["44-img020"], units["44-img035"]
t_april = (HERE / "print_1901-04-29.txt").read_text(encoding="utf-8").strip()
t_may = (HERE / "print_1901-05-07.txt").read_text(encoding="utf-8").strip()

p_april = align(april, t_april, site)
k1 = {g: v[0] for g, v in derive(p_april, site).items()}
occ = sum(g in k1 for g in may)
names, chars, controls = list(k1), list(k1.values()), []
for t in range(200):
    r, w = random.Random(1000 + t), chars[:]
    r.shuffle(w)
    controls.append(hits(may, t_may, dict(zip(names, w))))
print(f"key from 29 April alone: {len(k1)} new values; on 7 May {hits(may, t_may, k1)} of {occ} occurrences fall on "
      f"their character; best of 200 shuffled keys {max(controls)}")

k2 = derive(p_april + align(may, t_may, site), site)
rows = [l.split("\t") for l in (HERE / "key_values.tsv").read_text(encoding="utf-8").splitlines() if l[:4].isdigit()]
same = sum(k2.get(r[0], ("",))[0] == r[1] for r in rows)
print(f"both telegrams: {len(k2)} new values; {same} of the {len(rows)} in key_values.tsv come out the same")

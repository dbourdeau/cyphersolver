"""K6 on Grasse's letter of 4 April 1779. Usage: test_k6_grasse.py KEY CIPHER REFERENCE [CIPHER2 CRIBS ALIGN]"""
import random
import re
import sys
import unicodedata


def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe').replace('æ', 'ae'))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', s)


def old(s):
    return re.sub(r'oi(s|t|ent)', r'ai\1', s)


def load_key(p):
    return dict(l.rstrip('\n').split('\t')[:2] for l in open(p, encoding='utf-8') if l[0] != '#')


def groups(p):
    out = []
    for l in open(p, encoding='utf-8'):
        if l[0] in '#@':
            continue
        out += re.findall(r'\d+', re.sub(r'^(P\d-L\d+|\d+):', '', l))
    return out


def ops(a, b):
    n, m = len(a), len(b)
    D = [list(range(m + 1))]
    for i in range(1, n + 1):
        p, c, ai = D[-1], [i], a[i - 1]
        for j in range(1, m + 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (ai != b[j - 1])))
        D.append(c)
    eq = [False] * m
    i, j = n, m
    while i > 0 and j > 0:
        if D[i][j] == D[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            eq[j - 1] = a[i - 1] == b[j - 1]
            i -= 1
            j -= 1
        elif D[i][j] == D[i - 1][j] + 1:
            i -= 1
        else:
            j -= 1
    return D[n][m], eq


def score(key, nums, words):
    R = ''.join(words)
    d, eq = ops(''.join(norm(key.get(n, '')) for n in nums), R)
    pos = ok = 0
    for w in words:
        ok += all(eq[pos:pos + len(w)])
        pos += len(w)
    return ok / len(words), 1 - d / len(R)


def report(label, key, nums, words, controls=200):
    w, c = score(key, nums, words)
    line = f'{label}: {len(nums)} numbers, {sum(n in key for n in nums)} valued, {len(words)} words, {sum(map(len, words))} letters: words {w:.3f}, characters {c:.3f}'
    if controls:
        rng = random.Random(20261028)
        ns, vs = list(key), list(key.values())
        r = []
        for _ in range(controls):
            rng.shuffle(vs)
            r.append(score(dict(zip(ns, vs)), nums, words))
        mw, mc = max(x[0] for x in r), max(x[1] for x in r)
        line += f'; best of {controls} shuffled keys {mw:.3f} / {mc:.3f}'
        line += '; bar ' + ('PASSED' if c >= .85 and w >= .75 and w > mw and c > mc else 'NOT PASSED')
    print(line, flush=True)


if __name__ == '__main__':
    key, nums = load_key(sys.argv[1]), groups(sys.argv[2])
    text = ' '.join(l for l in open(sys.argv[3], encoding='utf-8') if l[0] != '#')
    words = [norm(w) for w in re.split(r"[\s'’\-]+", text) if norm(w)]
    report('primary', key, nums, words)
    report('old oi as ai', {k: old(norm(v)) for k, v in key.items()}, nums, [old(w) for w in words], 0)
    if len(sys.argv) > 4:
        report('second transcription', key, groups(sys.argv[4]), words, 0)
        g = set()
        for p in sys.argv[5:]:
            for l in open(p, encoding='utf-8'):
                if l[0] != '#' and re.search(r'\bG\b|; Grasse', l):
                    g.add(l.split('\t')[0])
        print('set G:', len(g), 'values,', sum(n in g for n in nums), 'numbers of the letter')
        report('K6 without set G', {k: v for k, v in key.items() if k not in g}, nums, words, 200)

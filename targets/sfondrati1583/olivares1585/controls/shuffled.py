#!/usr/bin/env python3
"""Control 2: the table against 200 shuffled tables for each letter. Choices: SHUFFLED-CHOICES.md, written before the run. Standard library, seeded.
    python shuffled.py ../.. > SHUFFLED.txt        (../.. = the targets/ folder of the repository, for the Spanish texts)"""
import collections, math, pathlib, random, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent)); sys.dont_write_bytecode = True
import decode as D
SEED, N, ADD = 20261230, 200, 0.01
targets = pathlib.Path(sys.argv[1])
FIXED = ('6', '9', 'e')
VOWELS = [k for k in D.KEY['alone'] if k in ('5', '7', '8', '18', '21', 'Δ', '17', '{')]


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i')


def is_break(t):
    s = t.replace('J', 'j')
    m = D.SIGN.fullmatch(t)
    return D.clear(t) or t.endswith('~') or any(k in D.KEY['word'] for k in (s, s.rstrip("^,':"))) or not m or m[1] == '60' or m[1] + m[2] in D.KEY['syllable']


def shuffled(rng):
    "rng None = the table itself"
    def perm(ks, vs):
        vs = list(vs)
        if rng:
            rng.shuffle(vs)
        return dict(zip(ks, vs))
    cons = [(k, b) for k in ('base', 'letter') for b in D.KEY[k] if b != '60']
    c = perm(cons, [D.KEY[k][b] for k, b in cons])
    alone = perm(VOWELS, [D.KEY['alone'][v] for v in VOWELS])
    alone.update({k: D.KEY['alone'][k] for k in FIXED})
    return dict(D.KEY, base={b: v for (k, b), v in c.items() if k == 'base'}, letter={b: v for (k, b), v in c.items() if k == 'letter'},
                mark=perm(D.KEY['mark'], D.KEY['mark'].values()), alone=alone)


def decode(ts, key):
    return ''.join(' ' if is_break(t) else norm(D.dec(t, key)[0]) for t in ts).split()


def grams(parts):
    return [p[i:i + 4] for p in parts for i in range(len(p) - 3)]


def spanish():
    read = lambda f: (targets / 'genova1580' / f).read_text(encoding='utf-8')     # these folders moved into genova1580 on 31 Dec 2026; the names printed are the old ones
    a = ' '.join(x.split('\n\n', 1)[1] for x in read('farnese1580/reading.md').split('\n## ')[1:])
    yield 'farnese1580/reading.md', [norm(x) for x in re.split(r'\[[^\]]*\]|\{[^}]*\}', a)]
    yield 'idiaquez1577/donjuan/plaintext_1410_110.txt', [norm(''.join(l for l in read('idiaquez1577/donjuan/plaintext_1410_110.txt').splitlines() if l[:1] != '#'))]
    f = 'idiaquez1577/dudout/rule_test_1410_69/clear_1410_70.txt'
    yield f, [norm(''.join(l.split('\t', 1)[1] for l in read(f).splitlines() if l.strip() and l[0] != '#'))]


C = collections.Counter()
print('Control 2: shuffled tables. Written by shuffled.py. Spanish texts, in targets/:')
for name, parts in spanish():
    C.update(grams(parts)); print(f'  {name}: {sum(map(len, parts))} letters')
total = sum(C.values()); floor = total + ADD * 26 ** 4
print(f'{total} sequences of 4 letters, {len(C)} different; add {ADD}; seed {SEED}; {N} tables for each letter; {len(D.KEY["base"]) + len(D.KEY["letter"]) - 1} consonant bases')


def score(parts):
    g = grams(parts)
    return sum(math.log10((C[x] + ADD) / floor) for x in g) / len(g), len(g)


for L in D.LETTERS:
    ts = [t for _, b in D.lines(f'transcription_{L}.txt') for t in b if '°' not in t]
    rng = random.Random(SEED)
    real, n = score(decode(ts, shuffled(None)))
    null = sorted((score(decode(ts, shuffled(rng)))[0] for _ in range(N)), reverse=True)
    mean = sum(null) / N; sd = (sum((x - mean) ** 2 for x in null) / N) ** .5
    print(f"1418,{L}: {n} sequences; table {real:.3f}; shuffled: best {null[0]:.3f}, mean {mean:.3f}, sd {sd:.3f}; "
          f"{'PASSES' if real > null[0] else 'FAILS'} ({sum(x >= real for x in null)} of {N} as good or better)")

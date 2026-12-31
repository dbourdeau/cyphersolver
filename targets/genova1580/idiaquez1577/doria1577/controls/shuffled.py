#!/usr/bin/env python3
"""Control 2 of CONTROLS-RULE.md: the table against 200 shuffled tables for each letter. Standard library, seeded.

    python shuffled.py ../key.tsv ../../../.. ../transcription_138.txt ../transcription_137.txt ../transcription_139.txt > SHUFFLED.txt

KEY = key.tsv; TARGETS = the targets/ folder of dbourdeau/cyphersolver (for the Spanish texts, none from these letters);
TRANSCRIPTION = the copies of the letters.
As the rule says: the values of the consonant bases (figures and plain letters) are permuted among the bases, the values of the
marks + . @ ° | among the marks, the values of the vowel signs among the vowel signs; code words are left out.
Left as they are, because the rule does not name them (this helps the shuffled tables): the signs written above (n s r l m, doubling),
the bar below (r becomes l) and the cancelled signs.
Score = mean over all 4-letter sequences of the decode of log10 (count + 0.01) / (N + 0.01 * 26**4), the counts from the Spanish texts.
u = v and i = j = y. No sequence runs across a code word, a plain number or clear text. Smoothing and seed fixed before the one run."""
import collections, math, pathlib, random, re, sys, unicodedata

SEED, N, ADD = 20261230, 200, 0.01
CANCEL = '²³⁴†'
key, targets, copies = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3:]
rows = [l.split('\t') for l in open(key, encoding='utf-8').read().splitlines()[1:]]
T = {k: {r[1]: r[2] for r in rows if r[0] == k} for k in ('vowel', 'base', 'mark', 'above', 'word')}


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i')


def is_word(t):
    "same test as decode.py: a code word, with a, s or n added to it"
    for s in T['word']:
        if t.startswith(s):
            r = t[len(s):]
            if (re.fullmatch(r'[+°]?[_^]?|[.]', r) and not (r == '.' and s[-1] != 'x') and not (s.isdigit() and r[:1] not in ('', '+'))):
                return True
    return False


def parse(t):
    "None = a break (code word or plain number); () = cancelled sign; else base, bar, mark, above"
    t = t.replace('?', '')
    if t[-1] in CANCEL:
        return ()
    if t.endswith('~') or is_word(t):
        return None
    return re.fullmatch(r"(\.?\d+|[A-Za-z])(=?)([+.@°|]?)([\^_v'`:]*)", t).groups()


def signs(f):
    out = []
    for l in open(f, encoding='utf-8'):
        if l.strip() and l[0] != '#':
            for t in re.findall(r'\{[^}]*\}|\S+', l.split(None, 1)[1]):
                out.append(None if t[0] == '{' else parse(t))
    return out


def decode(ss, vowel, base, mark):
    out = []
    for s in ss:
        if s is None:
            out.append(' ')
        elif s:
            b, bar, m, up = s
            v = vowel[b] if b in vowel else base[b]
            if bar:
                v = v.replace('r', 'l')
            if ':' in up:
                v += v
            out.append(norm(v + (mark[m] if m else '') + ''.join(T['above'][c] for c in up if c != ':')))
    return ''.join(out).split()


def grams(parts):
    return [p[i:i + 4] for p in parts for i in range(len(p) - 3)]


def spanish():
    # the folders named here moved into genova1580 on 31 Dec 2026; the names printed are the old ones
    a = (targets / 'genova1580/farnese1580/reading.md').read_text(encoding='utf-8').split('\n## ')[1:]
    a = ' '.join(x.split('\n\n', 1)[1] for x in a)
    a = [norm(x) for x in re.split(r'\[[^\]]*\]|\{[^}]*\}', a)]
    b = [norm(''.join(l for l in open(targets / 'genova1580/idiaquez1577/donjuan/plaintext_1410_110.txt', encoding='utf-8') if l[0] != '#'))]
    c = [norm(''.join(l.split('\t', 1)[1] for l in open(targets / 'genova1580/idiaquez1577/dudout/rule_test_1410_69/clear_1410_70.txt', encoding='utf-8')
                      if l.strip() and l[0] != '#'))]
    return [('farnese1580/reading.md (Farnese, 7 June 1580; holes left out)', a),
            ('idiaquez1577/donjuan/plaintext_1410_110.txt (decipherment of 1577)', b),
            ('idiaquez1577/dudout/rule_test_1410_69/clear_1410_70.txt (decipherment of 1577)', c)]


def permuted(d, rng):
    v = list(d.values())
    rng.shuffle(v)
    return dict(zip(d, v))


C = collections.Counter()
print('Control 2 of CONTROLS-RULE.md: shuffled tables. Written by shuffled.py.\nSpanish texts, in targets/:')
for name, parts in spanish():
    C.update(grams(parts))
    print(f'  {name}: {sum(map(len, parts))} letters')
total = sum(C.values())
print(f'{total} sequences of 4 letters, {len(C)} different; add {ADD}; seed {SEED}; {N} tables for each letter\n')
floor = total + ADD * 26 ** 4


def score(parts):
    g = grams(parts)
    return sum(math.log10((C[x] + ADD) / floor) for x in g) / len(g), len(g)


for f in copies:
    ss, rng = signs(f), random.Random(SEED)
    parts = decode(ss, T['vowel'], T['base'], T['mark'])
    real, n = score(parts)
    null = sorted((score(decode(ss, permuted(T['vowel'], rng), permuted(T['base'], rng), permuted(T['mark'], rng)))[0]
                   for _ in range(N)), reverse=True)
    mean = sum(null) / N
    sd = (sum((x - mean) ** 2 for x in null) / N) ** .5
    print(f"{pathlib.Path(f).name}: {sum(map(len, parts))} letters, {n} sequences; table {real:.3f}; shuffled: best {null[0]:.3f}, "
          f"mean {mean:.3f}, sd {sd:.3f}; {'PASSES' if real > null[0] else 'FAILS'} ({sum(x >= real for x in null)} of {N} as good or better)")

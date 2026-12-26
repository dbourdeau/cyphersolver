#!/usr/bin/env python3
"""python verification_kubafracek/control.py [keys]   shuffled-key control for the pages added on 2026-12-24.
Share of decoded letters covered by lexicon words of 4 letters or more (as in tools/holdout/measure.py), with key.tsv
and with the same letters dealt at random over the codes. Lexicons: the two the target already uses."""
import pathlib, random, re, statistics, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parent
LEX = {'de': R.parent / 'chemnitz1631/verification/de_lexicon.txt', 'la': R.parent / 'carpi1515/verification/r1_2026-11-28/lex_latin.txt'}
if len(sys.argv) > 3: LEX = {'de': sys.argv[2], 'la': sys.argv[3]}
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
key = {}
for l in open(R / 'key.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if l[0] != '#' and len(p) > 1: key[p[0]] = p[1]
letters = {k: v for k, v in key.items() if re.fullmatch('[a-z]', v)}
def runs(path):
    out = [[]]
    for l in open(path, encoding='utf-8'):
        for t in re.sub(r'\{[^}]*\}', ' | ', l.split(':', 1)[1]).split():
            t = t.rstrip('?:')
            if t in letters: out[-1].append(t)
            elif key.get(t) == 'NULL' or re.fullmatch('[a-z]+', t): pass
            else: out.append([])
    return [r for r in out if r]
def score(rs, k, lex):
    tot = cov = 0
    for r in rs:
        s = ''.join(k[t] for t in r); b = [0] * (len(s) + 1)
        for i in range(1, len(s) + 1):
            b[i] = b[i-1]
            for j in range(max(0, i - 14), i - 3):
                if s[j:i] in lex and b[j] + i - j > b[i]: b[i] = b[j] + i - j
        tot += len(s); cov += b[-1]
    return cov / tot
norm = lambda w: re.sub('[^a-z]', '', w.lower())
lex = {k: {norm(w) for w in open(p, encoding='utf-8')} for k, p in LEX.items()}
for n, lang in (('057R_060R', 'de'), ('064L', 'de'), ('080L_080R', 'la'), ('087L_088L', 'la')):
    rs = runs(R / f'transcription_{n}.txt'); real = score(rs, letters, lex[lang]); rnd = random.Random(1645); c = []
    for _ in range(N):
        v = list(letters.values()); rnd.shuffle(v); c.append(score(rs, dict(zip(letters, v)), lex[lang]))
    m, sd = statistics.mean(c), statistics.stdev(c)
    print(f'{n} {lang}: {sum(map(len, rs))} letters, key.tsv {real:.4f}; {N} shuffled keys mean {m:.4f}, sd {sd:.4f}, best {max(c):.4f}, as good or better {sum(x >= real for x in c)}, z {(real-m)/sd:.1f}')

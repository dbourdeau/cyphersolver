"""The 24 numbers of Dongola and Esna: add up the names, and ask how often chance would do as well.
Letters are numbers (the Greek way): units, tens, hundreds; 6 is ⲋ, 90 is ϥ, 900 is not needed. ϩ has no value."""
import json, os, random, itertools, bisect
os.chdir(os.path.dirname(os.path.abspath(__file__)))
V = {c: (i + 1) * 10 ** k for k, r in enumerate(('ⲁⲃⲅⲇⲉⲋⲍⲏⲑ', 'ⲓⲕⲗⲙⲛⲝⲟⲡϥ', 'ⲣⲥⲧⲩⲫⲭⲯⲱⳁ')) for i, c in enumerate(r)}
val = lambda w: sum(V.get(c, 0) for c in w)
num = lambda w: V[w[0]] * 1000 + val(w[1:]) if len(w) > 1 and V[w[0]] < 10 and V[w[1]] >= V[w[0]] else val(w)   # a unit in front = thousands
signs = open('signs_only.txt', encoding='utf8').read().split()
rows = [l.rstrip('\n').split('\t') for l in open('names.tsv', encoding='utf8')][1:]
print(len(signs), 'numbers,', sum(map(len, signs)), 'signs')
for w, r in zip(signs, rows):
    n = num(w); assert n == int(r[1]), (w, n, r)
    names = [x for x in r[3].split() if x[0] >= '\u2c80']
    for x in names: assert val(x) == int(r[4]), (x, val(x))
    print(f'{r[0]:>2} {w:5} {n:5}  ' + ('  '.join(f'{x} = {val(x)}' for x in names) + ('' if not names or val(names[0]) == n else '  (this copy differs)') if names else 'open'))
print('Agramatan:', ', '.join(f'{x} {val(x)}' for x in ('ⲁⲅⲣⲁⲙⲙⲁⲧⲁⲛ', 'ⲁⲅⲣⲁⲙⲁⲧⲁⲛ', 'ⲁⲅⲣⲁⲙⲙⲁⲧⲁ', 'ⲁⲕⲣⲁⲙⲁⲧⲁ', 'ⲁⲕϩⲣⲁⲙⲁⲧⲁ')), '- wanted 721 or 724')
# chance: random lists of 16 numbers (places 9-24), drawn from the letter sums of the words of 355 magical texts (pool.json)
pool = json.load(open('pool.json')); keys = [int(k) for k in pool]; cum = list(itertools.accumulate(pool.values()))
F1 = {val('ⲡⲁⲣⲁⲙ' + x + 'ⲣⲁ' + e) for x in 'ⲁⲉⲏⲓⲩ' for e in ('', 'ⲱ')}
F2 = {val(a + s + o + 'ⲣ' + p + 'ⲑⲓ' + q + 'ⲛ') for a in ('', 'ⲡ', 'ⲡⲉⲓ') for s in 'ⲥⲍⲯ' for o in ('ⲟ', 'ⲱ', 'ⲟⲩ') for p in ('ⲟ', 'ⲱ', 'ⲟⲩ') for q in ('ⲟ', 'ⲱ', 'ⲟⲩ')}
F3 = {val(m + e + l + i + 'ⲧ' + o + 'ⲛ') for m in 'ⲙⲡ' for e in 'ⲉⲏ' for l in 'ⲗⲣ' for i in 'ⲓⲏⲩ' for o in 'ⲟⲱ'}
def t9(n):   # two copies that differ in the first and in the last sign give four numbers to try
    a, b = random.randint(1, 9), random.randint(1, 9); t = n // 10 % 10 * 10
    return any(x * 100 + t + y in F1 for x in (n // 100, a) for y in (n % 10, b))
T = (t9, lambda n: n in F2, lambda n: n in F3)
random.seed(2); N = 300000
draw = lambda k: random.choices(keys, cum_weights=cum, k=k)
P = [sum(map(f, draw(N))) / N for f in T]
print('spellings allowed', len(F1), len(F2), len(F3), 'sums; one random number fits', ' / '.join(f'{100 * p:.1f}%' for p in P))
c = d = 0
for _ in range(N):
    o = [[f(n) for f in T] for n in draw(16)]
    d += any(o[k][0] and o[k + 1][1] and o[k + 2][2] for k in range(14))
    c += any(o[k][p[0]] and o[k + 1][p[1]] and o[k + 2][p[2]] for k in range(14) for p in itertools.permutations(range(3)))
print(f'... in the order Paramyra, Sourouthion, Meliton: {d}')
print(f'three neighbours that fit the three names, any place and any order: {c} of {N} random lists')

"""Control: does the table of the rule give Japanese better than other tables of the same kind?
Usage: python control.py          (run in this folder; writes control.txt)
Score: mean log10 probability per kana, interpolated 1-2-3-gram model of a kana text that has nothing to do with
these telegrams: Fukuzawa Yukichi, Gakumon no Susume, in telegraph kana (targets/motono1874/test/v1/work/lm).
Spelling is evened out on both sides (DI as ZI, DU as ZU, WO as O), because the telegrams write DI and WO."""
import collections, math, pathlib, random
import decode as D
HERE = pathlib.Path(__file__).parent
CORPUS = HERE.parent / 'motono1874/test/v1/work/lm/corpus_gakumon.txt'
EVEN = str.maketrans('ヂヅヲヰヱ', 'ジズオイエ')
SMALL = str.maketrans('ァィゥェォッャュョ', 'アイウエオツヤユヨ')
N = 5000

text = [l for l in (''.join(c for c in x.translate(SMALL).translate(EVEN) if 'ア' <= c <= 'ヴ')
                    for x in CORPUS.read_text(encoding='utf-8').splitlines()) if l]
c = [collections.Counter() for _ in range(4)]; ctx = [collections.Counter() for _ in range(4)]
for l in text:
    for i in range(len(l)):
        for n in (1, 2, 3):
            if i >= n - 1:
                g = l[i - n + 1:i + 1]; c[n][g] += 1; ctx[n][g[:-1]] += 1
total = sum(c[1].values())

def p(h, k):
    p1 = (c[1][k] + .5) / (total + 40)
    p2 = (c[2][h[-1:] + k] + 5 * p1) / (ctx[2][h[-1:]] + 5) if h else p1
    return (c[3][h[-2:] + k] + 5 * p2) / (ctx[3][h[-2:]] + 5) if len(h) > 1 else p2

msgs = [[x for x in ps if x != '60'] for ps in D.messages().values()]
memo = {}
def score(t):
    s = n = 0
    for ps in msgs:
        o = ''.join(t[x] for x in ps).translate(EVEN)
        for i, k in enumerate(o):
            q = (o[max(0, i - 2):i], k)
            if q not in memo: memo[q] = math.log10(p(*q))
            s += memo[q]; n += 1
    return s / n

def main():
    rng = random.Random(1900)
    real = D.table(); cells = list(real); signs = list(real.values()); r = score(real)
    out = ['corpus: %d kana; telegrams: %d kana' % (total, sum(map(len, msgs))), 'table of the rule: %.3f' % r]
    def rep(name, v):
        m = sum(v) / len(v); sd = (sum((x - m) ** 2 for x in v) / len(v)) ** .5
        out.append('%s (%d): best %.3f, mean %.3f, sd %.3f, at or above the table of the rule: %d' % (name, len(v), max(v), m, sd, sum(x >= r for x in v)))
    v = []
    for _ in range(N):
        q = signs[:]; rng.shuffle(q); v.append(score(dict(zip(cells, q))))
    rep('same 69 signs shuffled', v)
    keep, v = D.IROHA, []
    for _ in range(N):
        q = list(keep); rng.shuffle(q); D.IROHA = ''.join(q); v.append(score(D.table()))
    rep('same rule, order of the syllabary shuffled', v)
    D.IROHA = keep
    rep('table of the rule moved by 1 to 68 cells', [score(dict(zip(cells, signs[i:] + signs[:i]))) for i in range(1, 69)])
    D.IROHA = 'アイウエカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン'
    rep('same rule, order a-i-u-e-o', [score(D.table())]); D.IROHA = keep
    print('\n'.join(out)); (HERE / 'control.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')

if __name__ == '__main__': main()

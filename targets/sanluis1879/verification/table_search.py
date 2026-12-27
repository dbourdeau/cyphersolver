"""Can the table be found from the numbers alone, with no clear words and no look at the reading?
Annealing over tables of three alphabetical rows (a-j; k l ll m n ñ o p q r; s t u v x y z), the kind known from
diezgutierrez1878b, enriquez1879 and other Mexican folders here: order of the units figure, row of each tens figure,
column where s stands. Score: Spanish letter model es-modern, order 4, no spaces (lang/lm.py), mean per letter.
   python targets/sanluis1879/verification/table_search.py > targets/sanluis1879/verification/table_search.txt
Run after the key was known: it shows what the numbers alone give, it is not a blind solution. Seed fixed."""
import math, pathlib, random, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parents[2])]
import decode
from lang import lm
M = lm.load('es-modern', order=4, spaces=False)
ROWS = ['a b c d e f g h i j'.split(), 'k l ll m n ñ o p q r'.split(), 's t u v x y z'.split()]
TOK = [t for t, _ in decode.signs()]; K = decode.key()

def text(tok, st):
    col, row, off = st; out = []
    for t in tok:
        r, c = row[int(t[0]) - 1], col[int(t[1])]
        out.append(ROWS[r][c - (off if r == 2 else 0)] if r < 2 or 0 <= c - off < 7 else '')
    return out

def score(tok, st):
    s = text(tok, st); miss = s.count('')
    return M.per_char(''.join(s).replace('ñ', 'n')) - 0.1 * miss

def anneal(tok, rng, steps=12000):
    st = (rng.sample(range(10), 10), [rng.randrange(3) for _ in range(9)], rng.randrange(4)); cur = score(tok, st); best = (cur, st)
    for i in range(steps):
        T = 0.25 * (0.02 / 0.25) ** (i / steps); col, row, off = list(st[0]), list(st[1]), st[2]; u = rng.random()
        if u < 0.6: a, b = rng.sample(range(10), 2); col[a], col[b] = col[b], col[a]
        elif u < 0.9: row[rng.randrange(9)] = rng.randrange(3)
        else: off = rng.randrange(4)
        new = (col, row, off); x = score(tok, new)
        if x >= cur or rng.random() < math.exp((x - cur) / T):
            st, cur = new, x
            if cur > best[0]: best = (cur, st)
    return best

def run(tok, rng, restarts): return sorted((anneal(tok, rng) for _ in range(restarts)), key=lambda b: -b[0])
def show(st): return ' '.join(sorted('0123456789', key=lambda u: st[0][int(u)])) + ' | rows of tens 1-9: ' + ' '.join(str(r + 1) for r in st[1]) + f' | s in column {st[2] + 1}'

if __name__ == '__main__':
    restarts, nulls = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (30, 40)
    order = '5743120986'; true = ([order.index(u) for u in '0123456789'], [0, 1, 0, 1, 0, 1, 2, 2, 2], 1)
    assert text(TOK, true) == [K[t] for t in TOK]
    rng = random.Random(1879)
    print(f'table of key.tsv: {score(TOK, true):.3f}  {show(true)}')
    res = run(TOK, rng, restarts)
    print(f'search on the 88 numbers, {restarts} starts: best {res[0][0]:.3f}; starts that end on the best table: {sum(abs(r[0] - res[0][0]) < 1e-9 for r in res)}')
    for x, st in res[:1]:
        s = text(TOK, st); print('  ', show(st)); print('  ', ''.join(c or '·' for c in s)); print(f'   letters as in key.tsv: {sum(a == K[t] for a, t in zip(s, TOK))} of {len(TOK)}')
    b = []
    for _ in range(nulls):
        t = TOK[:]; rng.shuffle(t); b.append(run(t, rng, max(3, restarts // 5))[0][0])
    print(f'same search on {nulls} shuffles of the 88 numbers ({max(3, restarts // 5)} starts each): best {max(b):.3f}, mean {sum(b) / len(b):.3f}; at or above the best on the real order: {sum(x >= res[0][0] for x in b)}')

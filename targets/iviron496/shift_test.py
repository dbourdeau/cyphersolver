"""Is the twelve-place shift the best of all simple shifts, and would shuffled letters do as well?

    python targets/iviron496/shift_test.py

All 47 other-than-plain keys that move the 24-letter Greek alphabet, forwards (23) or reversed (24), scored with the Greek letter model of
lang/; then the best of the same 47 keys on 1,000 shuffles of the same 30 letters (seed 1618). Prints only; writes nothing."""
import pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1]))
sys.stdout.reconfigure(encoding='utf-8')
from lang import lm
A = 'αβγδεζηθικλμνξοπρστυφχψω'
C = [x for l in (H/'cipher.txt').read_text(encoding='utf8').splitlines() if l[:1] == 'L' for x in l.split()[1:] if x != '/']
KEYS = [(1, k) for k in range(1, 24)] + [(-1, k) for k in range(24)]
M = lm.load('el-phonetic', spaces=False)
def score(c, d, k): return M.per_char(lm.norm(''.join(A[(d*A.index(x)+k) % 24] for x in c), 'greek', spaces=False))
r = sorted(((score(C, d, k), d, k) for d, k in KEYS), reverse=True)
for s, d, k in r[:4]: print(round(s, 3), 'forward' if d > 0 else 'reversed', k, ''.join(A[(d*A.index(x)+k) % 24] for x in C))
rnd = random.Random(1618); n = 0; best = []
for _ in range(1000):
    c = C[:]; rnd.shuffle(c); best.append(max(score(c, d, k) for d, k in KEYS))
print('shuffles as good as the true order:', sum(b >= r[0][0] for b in best), 'of 1000; best shuffle', round(max(best), 3))

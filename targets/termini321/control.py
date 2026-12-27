"""Control for IG XIV 321: random swap alphabets against the numeral cipher.
Each random alphabet pairs 24 of the 27 Greek numeral letters at random and leaves three unpaired, as the numeral cipher pairs its own.
The output is scored line by line with the shared letter model el-phonetic (modern Greek spelled by sound, so a rough guide only).
Run from anywhere: python control.py [N]"""
import pathlib, random, re, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1]))
from lang import lm
M = lm.load('el-phonetic')
LINES = [l.split()[1:] for l in (H/'cipher.txt').read_text(encoding='utf8').splitlines() if l and l[0] != '#']
KEY = dict(l.split('\t')[:2] for l in (H/'key.tsv').read_text(encoding='utf8').splitlines() if l and l[0] != '#')
UNITS = 'αβγδεϛζηθικλμνξοπϙρστυφχψωϡ'
def sound(s):
    s = re.sub('ου|αι|ει|οι|η|υ|ω', lambda m: {'ου': 'ου', 'αι': 'ε', 'ω': 'ο'}.get(m[0], 'ι'), s)
    return re.sub(r'(.)\1', r'\1', s)
def score(k):
    t = [sound(''.join(k[c] for c in l if c != '/')) for l in LINES]
    # the first line (two initials) and the last (abbreviations and a number) are not words: only lines 2 and 3 are scored
    # ϛ ϙ ϡ are numbers, not letters: each costs -6, about the rarest letter of the model
    return sum(M.score(x) - 6*sum(c not in M.alpha for c in x) for x in t[1:3]) / sum(map(len, t[1:3]))
if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    r = random.Random(321); base = score(KEY); better = 0; seen = []
    for _ in range(n):
        p = list(UNITS); r.shuffle(p)
        k = {c: c for c in UNITS}
        for a, b in zip(p[:12], p[12:24]): k[a], k[b] = b, a
        s = score(k); better += s >= base; seen.append(s)
    seen.sort()
    print('key: %.2f per letter; random alphabets: median %.2f, best %.2f; as good or better: %d of %d' % (base, seen[n//2], seen[-1], better, n))

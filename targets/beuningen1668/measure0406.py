"""Frozen measurement for view 546: consensus of two blind copies, rule of beuningen1668, no number changed.
Usage: python measure0406.py   (needs bigrams_nl.tsv, copy0406_A.txt, copy0406_B.txt beside it)"""
import difflib, math, pathlib, random, re
H = pathlib.Path(__file__).resolve().parent
A = 'abcdefghiklmnopqrstvwxyz'
C = {a + b: 1 for a in A for b in A}
for l in (H / 'bigrams_nl.tsv').read_text().splitlines():
    p, n = l.split('\t'); C[p] += int(n)
S = {a: sum(C[a + b] for b in A) for a in A}

def load(f):
    """Per line: ([[number, break before it]], break at the end). Breaks: ; , : or a clear word."""
    out = []
    for l in (H / f).read_text(encoding='utf-8').splitlines():
        if not re.match(r'L\d', l): continue
        l = re.sub(r'\([^)]*\)', '', l.split(':', 1)[1])
        L, br = [], False
        for t in re.findall(r'\[[^\]]*\]|[;:,]|\d+', l):
            if t.isdigit(): L.append((int(t), br)); br = False
            else: br = True
        out.append((L, br))
    return out

def single(x):
    o, c = [], False
    for L, e in x:
        o += [(n, br or (i == 0 and c)) for i, (n, br) in enumerate(L)]; c = e
    return o

def merge(a, b):
    out, carry, same = [], False, 0
    for (x, ex), (y, ey) in zip(a, b):
        first = True
        sm = difflib.SequenceMatcher(None, [n for n, _ in x], [n for n, _ in y], autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            for k in range(max(i2 - i1, j2 - j1)):
                p = x[i1 + k] if i1 + k < i2 else None
                q = y[j1 + k] if j1 + k < j2 else None
                brk = any(z and z[1] for z in (p, q)) or (first and carry); first = False
                same += op == 'equal'
                out.append((p[0] if op == 'equal' else None, brk))
        carry = ex or ey
    return out, same

def score(seq, alpha=A, shift=0):
    k = prev = None; v = []; words = ['']
    for n, brk in seq:
        if brk: prev = None; words.append('')
        if n is None: prev = None; words[-1] += '.'; continue
        if n >= 100: prev = None; words += ['#%d' % n, '']; continue
        if n <= 24: k = n; prev = None; words[-1] += '<%d>' % n; continue
        if n < 28 or k is None: prev = None; words[-1] += '.'; continue
        c = alpha[(k - 1 + shift + (n - 28) // 3) % 24]; words[-1] += c
        if prev: v.append(math.log(C[prev + c] / S[prev]))
        prev = c
    return (sum(v) / len(v) if v else None), len(v), ' '.join(w for w in words if w)

if __name__ == '__main__':
    a, b = load('copy0406_A.txt'), load('copy0406_B.txt')
    M, same = merge(a, b)
    print('numbers aligned %d, the same in both copies %d (%d%%)' % (len(M), same, 100 * same // len(M)))
    for name, seq in (('consensus (decisive)', M), ('copy A alone', single(a)), ('copy B alone', single(b))):
        t, n, w = score(seq); rnd = random.Random(16680406); ctl = []
        for _ in range(200):
            z = list(A); rnd.shuffle(z); ctl.append(score(seq, ''.join(z))[0])
        sh = [score(seq, shift=s)[0] for s in range(1, 24)]
        print('%s: %d letter pairs' % (name, n))
        if n:
            print('  true rule %.3f; 200 shuffled alphabets: best %.3f, at or above %d; 23 other settings: best %.3f, at or above %d'
                  % (t, max(ctl), sum(c >= t for c in ctl), max(sh), sum(c >= t for c in sh)))
        print('  ' + w)

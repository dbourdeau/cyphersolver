"""Rule of ../key.tsv (Andrew Beling), unchanged, on Amerongen's letter of 13 October 1672: python3 -I -B decode.py [--test]
The capital is the first letter of the word and stands at 25; 24-letter alphabet; runs 25-48, 49-72, 73-96. It holds until the next capital."""
import os, random, re, sys
D = os.path.dirname(os.path.abspath(__file__)); AL = 'abcdefghiklmnopqrstuwxyz'
CODE = dict(l.split('\t')[:2] for l in open(os.path.join(D, 'codes.tsv'), encoding='utf-8').read().split('\n')[1:] if l)
def words():
    cap = None; cur = []; out = []; on = False
    def end():
        nonlocal cur
        if cur: out.append((loc, cap, cur)); cur = []
    loc = None
    for l in open(os.path.join(D, 'v226_B.txt'), encoding='utf-8'):
        if l[0] == '#' or '|' not in l: continue
        i, t = l.rstrip('\n').split('|', 1)
        for x in re.findall(r'\{|\}|\d+|[A-Za-z]+|,', re.sub('~~.*?~~', '', t)):
            if x == '{': on = True; continue
            if x == '}': on = False
            if not on or x == ',': end(); continue
            if x.isalpha(): end(); cap = {'V': 'u', 'J': 'i'}.get(x, x.lower()); cur = [25]; loc = i
            elif len(x) > 2: end(); out.append((i, None, x))
            else:
                if not cur: loc = i
                cur.append(int(x))
    end(); return out
def dec(cap, w, al=AL): return ''.join(al[(al.index(cap) + n - 25) % 24] for n in w)
def norm(s): return re.sub('[^a-z]', '', s.lower().replace('ij', 'i').replace('y', 'i').replace('j', 'i').replace('v', 'u').replace('c', 'k').replace('w', 'uu'))
def lcs(a, b):
    p = [0] * (len(b) + 1)
    for x in a:
        q = [0]
        for j, y in enumerate(b): q.append(p[j] + 1 if x == y else max(p[j + 1], q[j]))
        p = q
    return p[-1]
W = words()
if '--test' not in sys.argv:
    for loc, c, w in W: print(loc, f'<{w}> {CODE[w]}' if c is None else dec(c, w), sep='\t')
else:
    L = [(c, w) for _, c, w in W if c and len(w) > 2]
    for cp in 'CD':
        t = ' '.join(l.split('|', 1)[1].strip() for l in open(os.path.join(D, f'clear_v225_{cp}.txt'), encoding='utf-8') if '|' in l and l[0] != '#')
        C = [norm(x) for x in re.findall(r"[A-Za-z']+", re.sub(r'[()_^?]', '', re.sub(r'~~.*?~~', '', t))) if norm(x)]
        f = lambda al: lcs([norm(dec(c, w, al)) for c, w in L], C); s = []
        for seed in (20261223, 1673):
            g = random.Random(seed)
            for _ in range(200):
                a = list(AL); g.shuffle(a); s.append(f(''.join(a)))
        print('clear copy', cp, 'words', len(L), 'found', f(AL), 'best of 400 shuffled alphabets', max(s))

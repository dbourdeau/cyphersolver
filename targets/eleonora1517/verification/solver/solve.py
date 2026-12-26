#!/usr/bin/env python3
"""Monoalphabetic solver with word divisions, for cipher runs written as space-separated sign labels, '/' = word space.
usage:
  solve.py build                       build model.pkl from the Italian corpora named in CORPORA
  solve.py run CIPHER.txt [restarts]   solve; prints best keys and decodes
  solve.py plants N LEN [restarts]     N planted Italian messages of about LEN letters (random keys), report recovery
  solve.py shuffles CIPHER.txt N       N shuffles of the cipher tokens (word lengths kept), best scores
Scoring: character 4-gram log-prob with word boundaries (space as a symbol) + bonus for decoded words found in the lexicon.
"""
import sys, os, re, math, random, pickle, collections, unicodedata
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(H, '..', '..', '..'))
CORPORA = ['output/batch_italy_gonzaga_2026-12-12/amante_1896_by_page.txt',
           'output/capponi_pontieri_2026-12-06/nuciforo.txt']
LEX = 'output/finish_bianco1466_2026-12-18/freeze/lex_italian.txt'
ALPHA = 'abcdefghilmnopqrstuxz'   # early-modern: j->i, v->u, k,w,y folded
def norm(t):
    t = unicodedata.normalize('NFKD', t.lower())
    t = ''.join(c for c in t if not unicodedata.combining(c))
    t = t.replace('j', 'i').replace('v', 'u').replace('k', 'c').replace('w', 'u').replace('y', 'i')
    t = re.sub(r'[^a-z]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()
def build():
    txt = ' '.join(norm(open(os.path.join(ROOT, c), errors='replace').read()) for c in CORPORA)
    txt = ' ' + txt + ' '
    C = collections.Counter(txt[i:i+4] for i in range(len(txt)-3))
    C3 = collections.Counter(txt[i:i+3] for i in range(len(txt)-2))
    lex = set(w.strip() for w in open(os.path.join(ROOT, LEX)) if w.strip())
    wc = collections.Counter(txt.split())
    lex |= {w for w, n in wc.items() if n >= 5 and len(w) <= 14}
    pickle.dump({'q': dict(C), 't': dict(C3), 'lex': lex, 'n': len(txt), 'sample': txt[:400000]}, open(os.path.join(H, 'model.pkl'), 'wb'))
    print('chars', len(txt), 'quadgrams', len(C), 'lex', len(lex))
M = None
def load():
    global M, QL, FLOOR
    if M is None:
        M = pickle.load(open(os.path.join(H, 'model.pkl'), 'rb'))
        tot3 = M['t']
        QL = {k: math.log(v / tot3[k[:3]]) for k, v in M['q'].items() if k[:3] in tot3}
        FLOOR = -9.5
    return M
def score(text):
    t = ' ' + text + ' '
    s = 0.0
    for i in range(len(t)-3):
        s += QL.get(t[i:i+4], FLOOR)
    words = text.split()
    bonus = sum(1.5 * min(len(w), 6) for w in words if len(w) >= 2 and w in M['lex'])
    return s + bonus
def parse(path):
    words = []
    for line in open(path):
        line = line.split('#')[0].strip()
        if not line: continue
        for w in line.split('/'):
            toks = w.split()
            if toks: words.append(toks)
    return words
def decode(words, key):
    return ' '.join(''.join(key.get(t, '?') for t in w) for w in words)
def anneal2(words, iters=60000, seed=None):
    """clean version: proposals copy the key; one-sign-one-letter not enforced (homophones allowed)."""
    rnd = random.Random(seed)
    signs = sorted({t for w in words for t in w})
    letters = list(ALPHA)
    key = {s: rnd.choice(letters) for s in signs}
    cur = score(decode(words, key)); best = (cur, dict(key))
    for it in range(iters):
        T = 10.0 * (1 - it / iters) + 0.15
        k2 = dict(key)
        if rnd.random() < 0.6:
            k2[rnd.choice(signs)] = rnd.choice(letters)
        else:
            a, b = rnd.choice(signs), rnd.choice(signs); k2[a], k2[b] = k2[b], k2[a]
        new = score(decode(words, k2))
        if new >= cur or rnd.random() < math.exp((new - cur) / T):
            key, cur = k2, new
            if cur > best[0]: best = (cur, dict(key))
    return best
def solve(words, restarts=20, iters=60000, seed0=0):
    load()
    res = [anneal2(words, iters, seed0 + r) for r in range(restarts)]
    res.sort(key=lambda x: -x[0])
    return res
def plant(n, L, restarts, iters=60000):
    load(); rnd = random.Random(7)
    smp = M['sample']; out = []
    for k in range(n):
        i = rnd.randrange(0, len(smp) - L * 3); seg = smp[i:i + L * 2]
        seg = seg[seg.find(' ') + 1:]
        words = []; cnt = 0
        for w in seg.split():
            words.append(w); cnt += len(w)
            if cnt >= L: break
        perm = list(ALPHA); rnd.shuffle(perm); enc = dict(zip(ALPHA, ['s%02d' % j for j in range(len(ALPHA))]))
        cw = [[enc[c] for c in w] for w in words]
        best = solve(cw, restarts, iters, 100 * k)[0]
        dec = decode(cw, best[1]); truth = ' '.join(words)
        acc = sum(a == b for a, b in zip(dec, truth) if b != ' ') / max(1, sum(1 for b in truth if b != ' '))
        out.append(acc); print(f'plant {k}: {acc:.2f}  {truth[:70]}\n         {dec[:70]}', flush=True)
    print('mean letter recovery', sum(out) / len(out))
def shuffles(path, n, restarts):
    load(); words = parse(path); toks = [t for w in words for t in w]; lens = [len(w) for w in words]
    rnd = random.Random(11); scores = []
    for k in range(n):
        rnd.shuffle(toks); it = iter(toks); sw = [[next(it) for _ in range(l)] for l in lens]
        b = solve(sw, restarts, 60000, 1000 * k)[0]; scores.append(b[0] / len(toks)); print(f'shuffle {k}: {b[0]/len(toks):.3f}  {decode(sw, b[1])[:80]}', flush=True)
    print('shuffle scores per sign', sorted(scores))
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build': build()
    elif cmd == 'run':
        load(); words = parse(sys.argv[2]); R = int(sys.argv[3]) if len(sys.argv) > 3 else 20
        n = sum(len(w) for w in words)
        res = solve(words, R)
        for sc, key in res[:5]:
            print(f'{sc/n:.3f}', decode(words, key)); print('   ', ' '.join(f'{s}={key[s]}' for s in sorted(key)))
    elif cmd == 'plants': plant(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 10)
    elif cmd == 'shuffles': shuffles(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 6)

def plantfile(path, n, L, restarts):
    load(); rnd = random.Random(23); txt = norm(open(path).read()); ws = txt.split(); out = []
    for k in range(n):
        i = rnd.randrange(0, max(1, len(ws) - 40)); words = []; cnt = 0
        for w in ws[i:]:
            words.append(w); cnt += len(w)
            if cnt >= L: break
        enc = {c: 's%02d' % j for j, c in enumerate(ALPHA)}
        cw = [[enc[c] for c in w] for w in words]
        best = solve(cw, restarts, 60000, 500 * k)[0]
        dec = decode(cw, best[1]); truth = ' '.join(words)
        acc = sum(a == b for a, b in zip(dec, truth) if b != ' ') / max(1, sum(1 for b in truth if b != ' '))
        out.append(acc); print(f'plant {k}: {acc:.2f}  {truth[:70]}\n         {dec[:70]}', flush=True)
    print('mean letter recovery', sum(out) / len(out))
if len(sys.argv) > 1 and sys.argv[1] == 'plantfile': plantfile(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))

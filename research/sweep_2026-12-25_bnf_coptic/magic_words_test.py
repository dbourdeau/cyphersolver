"""Are any published "magic words" of the Greek Magical Papyri text in the Coptic atbash cipher?

Input directory (argument 1) holds, not in the repo:
  betz_sq.txt       text layer of Betz, The Greek Magical Papyri in Translation (magic words in capitals, omega read as 6 or a lozenge)
  corp/nt.zip       CopticScriptorium sahidica.nt_TT.zip (Sahidic New Testament)
  corp/NN-*.txt     MorphGNT files (61-Mt 64-Jn 65-Ac 66-Ro train, 87-Re held out)
Arguments 2 and 3: number of random keys, and one of the four parts (0-3) to run alone.
Every run of capitals is turned back into Greek letters (E = epsilon or eta, O = omicron or omega: the best choice is taken),
deciphered with the atbash key and with random keys of the same type, and scored by a Coptic and a Greek letter 4-gram model.
"""
import sys, re, json, html, unicodedata, zipfile, os, random
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang.lm import DenseLM

D = sys.argv[1]; NK = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
A = 'αβγδεϛζηθικλμνξοπϥρστυφχψωϡϣϩϫϭϯ'; IX = {c: i for i, c in enumerate(A)}; N = len(A); O = 4
rng = np.random.default_rng(7); random.seed(7)

# ---------- cipher keys: involutions on the 27 number-letters with 3 fixed points; the last 5 letters stay
ATB = np.arange(N)
for r in range(3):
    for i in range(9): ATB[r*9+i] = r*9+8-i
def rand_key():
    k = np.arange(N); p = rng.permutation(27)
    for a, b in zip(p[:12], p[12:24]): k[a], k[b] = b, a
    return k
KEYS = np.stack([ATB, np.arange(N)] + [rand_key() for _ in range(NK)])      # 0 = atbash, 1 = plain, rest random

# ---------- language models
COP = dict(zip('ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡϥⲣⲥⲧⲩⲫⲭⲯⲱϡϣϩϫϭϯ', A))
def coptic(t): return ''.join(COP.get(c, '') for c in unicodedata.normalize('NFD', t.lower()))
def greek(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn').replace('ς', 'σ')
    return ''.join(c for c in t if c in IX)
z = zipfile.ZipFile(f'{D}/corp/nt.zip'); cop_tr, cop_te = [], []
for n in sorted(z.namelist()):
    if not n.endswith('.tt'): continue
    w = coptic(''.join(re.findall(r'<norm [^>]*?norm="([^"]*)"', html.unescape(z.read(n).decode('utf8')))))
    (cop_te if 'Revelation' in n or n.startswith('66') else cop_tr).append(w)
def gnt(f): return greek(' '.join(l.split(' ')[3] for l in open(f'{D}/corp/{f}.txt', encoding='utf8') if l.strip()))
gr_tr = ''.join(gnt(f) for f in ('61-Mt', '64-Jn', '65-Ac', '66-Ro')); gr_te = gnt('87-Re')
cop_tr, cop_te = ''.join(cop_tr), ''.join(cop_te)
TAB = {}
for name, txt in (('Coptic', cop_tr), ('Greek', gr_tr)):
    TAB[name] = DenseLM.build(txt, O, A).lp.reshape((N,)*O)

# ---------- scoring: best reading of the ambiguous letters, for all keys at once
def score(seq, tab):
    """seq: list of tuples of possible ciphertext indices. Returns mean log P per letter for every key."""
    K = len(KEYS); L = len(seq)
    opts = [KEYS[:, [s[0], s[-1]]] for s in seq]                             # (K,2)
    st = np.full((K, 2, 2, 2), 0.0, np.float32); kk = np.arange(K)[:, None, None, None, None]
    a, b, c = (np.arange(2),)*3
    for i in range(3, L):
        x = opts[i-3][:, :, None, None, None]; y = opts[i-2][:, None, :, None, None]
        u = opts[i-1][:, None, None, :, None]; v = opts[i][:, None, None, None, :]
        st = (st[:, :, :, :, None] + tab[x, y, u, v]).max(axis=1)
    return st.reshape(K, -1).max(axis=1) / (L-3)
def zs(seq):
    """best z over language and direction, per key; and the details for atbash"""
    best = None; det = []
    for name, tab in TAB.items():
        for d, q in (('fwd', seq), ('back', seq[::-1])):
            s = score(q, tab); r = s[2:]; zz = (s-r.mean())/r.std(); det.append((float(zz[0]), name, d, float(s[0]), float(zz[1])))
            best = zz if best is None else np.maximum(best, zz)
    return best, max(det)

# ---------- transliteration -> possible Greek letters
DI = [('TH', 'θ'), ('PH', 'φ'), ('CH', 'χ'), ('PS', 'ψ'), ('OU', 'ου')]
SI = {'A':'α','B':'β','G':'γ','D':'δ','E':'εη','Z':'ζ','I':'ι','J':'ι','K':'κ','L':'λ','M':'μ','N':'ν','X':'ξ','O':'οω','0':'οω','6':'ω','◊':'οω','P':'π',
      'R':'ρ','S':'σ','T':'τ','Y':'υ','U':'υ','V':'υ','F':'ϥ','Q':'ϥ'}
def togreek(t):
    out = []; i = 0
    while i < len(t):
        for d, g in DI:
            if t.startswith(d, i): out += [(IX[c],)*2 for c in g]; i += 2; break
        else:
            g = SI.get(t[i])
            if g: out.append(tuple(IX[c] for c in (g if len(g) == 2 else g*2)))
            i += 1
    return out
def degrade(t):                                                              # a true ciphertext seen through the same transliteration
    e, h, o, w = (IX[c] for c in 'εηοω'); r = []
    for c in t:
        i = IX[c]
        if c == 'ϡ': continue                                                # lost, the worst case
        r.append((e, h) if i in (e, h) else (o, w) if i == o else (i, i))
    return r
def runs(s):
    s = re.sub(r'[\ufffe\u00ad]|-\s*\r?\n', '', s); out = []; cur = []; last = None
    for m in re.finditer(r"[A-Za-z60◊][A-Za-z60◊]*", s):
        w = m.group(); cap = not re.search('[a-z]', w) and re.search('[A-Z]', w) and w not in ('NN', 'PGM', 'PDM', 'I', 'DMG', 'CMG') and not re.fullmatch('[IVXLC]{2,}|PGM[IVXLC]+', w)
        gap = s[last:m.start()] if last is not None else ''
        if cap and cur and not re.search('[a-z]', gap) and len(gap) < 25: cur.append(w)
        elif cap: out.append(cur) if cur else None; cur = [w]; pos = m.start(); out_pos.append(pos)
        elif re.search('[a-z]', w) and cur: out.append(cur); cur = []
        if cap: last = m.end()
    if cur: out.append(cur)
    return out
out_pos = []

S = open(f'{D}/betz_sq.txt', encoding='utf8').read()
a, b = 252734, S.index('PGM IV. 3209-54')+6000
cut = {'PGM IV': S[a:b], 'other PGM': S[S.index('PGM I. 1-42') if 'PGM I. 1-42' in S else 60000:a]+' x '+S[b:1290000]}

def windows(seq, W):
    if len(seq) <= W: return [seq]
    return [seq[i:i+W] for i in range(0, len(seq)-W+1, max(1, W//2))] + ([seq[-W:]] if (len(seq)-W) % max(1, W//2) else [])
res = {}
print('letters: Coptic train', len(cop_tr), 'Greek train', len(gr_tr))
# positive control: KYP T7016 (P. Mich. 603), as the scribe wrote it, with his errors
T = coptic('ϥⲑⲡϥⲑⲡⲱⲑⲑⲥⲁϯⲟⲩⲛⲟϥⲙⲗⲭϩⲝⲗⲯⲙⲗⲭⲉⲭⲯⲣⲗⲱⲭⲛⲃⲝⲕⲉⲝⲯⲗⲉⲏⲗⲉⲛⲩⲣⲥⲝⲉⲛϥⲝϩⲛⲯϭⲝⲝⲕⲉⲩⲱⲕⲉⲯⲉϩⲟⲥⲉϥⲕⲥ')
cs = [zs(degrade(w)) for w in (T, T[:40], T[:24], T[24:48])]
print('control T7016: z =', [(round(float(b[0]), 1), d[1], d[2]) for b, d in cs])
sys.stdout.flush()
PARTS = [('PGM IV', 24), ('PGM IV', 16), ('PGM IV', 40), ('other PGM', 24)]
WHICH = [int(sys.argv[3])] if len(sys.argv) > 3 else range(4)                # one part per process when given
for part, W in (PARTS[i] for i in WHICH):
    out_pos.clear(); rr = [' '.join(r) for r in runs(cut[part])]
    items = []
    for r in rr:
        g = togreek(r)
        if len(g) >= 10: items += [(r, w) for w in windows(g, W) if len(w) >= 10]
    B = []; det = []
    for r, w in items: x, d = zs(w); B.append(x); det.append(d)
    B = np.stack(B); mx = B.max(axis=0); rnd = mx[2:]
    thr = float(np.quantile(rnd, .95)); p = float((np.sum(rnd >= mx[0])+1)/(len(rnd)+1))
    pw = {}
    for lang, te in (('Coptic', cop_te), ('Greek', gr_te)):                  # power: true cipher passages of this window length
        for noise in (0, .1):                                                # share of letters replaced at random, for scan errors
            hit = 0
            for _ in range(100):
                i = random.randrange(len(te)-W); c = ''.join(A[ATB[IX[c]]] for c in te[i:i+W])
                hit += zs(degrade(''.join(random.choice(A[:26]) if random.random() < noise else x for x in c)))[0][0] > thr
            pw[f'{lang}, {int(noise*100)}% errors'] = round(hit/100, 2)
    top = sorted(range(len(items)), key=lambda i: -B[i, 0])[:12]; q = [KEYS[0]]
    def dec(w, how):
        w = w[::-1] if how == 'back' else w
        return ''.join(A[ATB[s[0]]] if s[0] == s[1] else '('+A[ATB[s[0]]]+A[ATB[s[1]]]+')' for s in w)
    res[f'{part} {W}'] = {'runs': len(rr), 'runs_tested': len({r for r, _ in items}), 'windows': len(items), 'letters': sum(len(togreek(r)) for r in {r for r, _ in items}),
        'F_or_Q': sum(len(re.findall('[FQ]', r)) for r in {r for r, _ in items}),
        'atbash_best': round(float(mx[0]), 2), 'plain_best': round(float(mx[1]), 2), 'random_best_median': round(float(np.median(rnd)), 2), 'random_best_95pct': round(thr, 2), 'p': round(p, 3), 'power_at_95pct': pw,
        'plain_p': round(float((np.sum(rnd >= mx[1])+1)/(len(rnd)+1)), 3), 'plain_top': [items[i][0][:120] for i in sorted(range(len(items)), key=lambda i: -B[i, 1])[:4]],
        'top': [{'z': round(float(B[i, 0]), 2), 'lang': det[i][1], 'dir': det[i][2], 'words': items[i][0][:160], 'deciphered': dec(items[i][1], det[i][2])} for i in top]}
    v = res[f'{part} {W}']; print(part, W, {k: x for k, x in v.items() if k != 'top'}); [print('   ', t) for t in v['top'][:8]]; sys.stdout.flush()
json.dump(res, open(f'{D}/result_{"".join(map(str, WHICH))}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)

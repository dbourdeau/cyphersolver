"""Phrase search that tolerates misreadings: common words and phrases enciphered with the next consonant for each vowel, looked for in lines
dense in b f k p x and poor in vowels, by weighted edit distance (cheap costs for letters the machine reader confuses). The same phrases under
wrong keys are the control. Words of 4+ letters found in more than 5 books are left out first.
usage: python -X utf8 crib.py file.jsonl vocab_dir out.tsv [workers] [offset,offset,...  only these books]"""
import sys, os, json, time
import numpy as np
from numba import njit
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from core import IX, NL, OTHER, wdf
GAP = 26   # stands for a known word left out

CRIBS = '''libersancti liberiste istumlibrum sanctimarie sanctipetri sanctimartini sanctibenedicti sanctidionisii sanctigermani sanctistephani sanctiuincentii
sanctimichaelis sanctiiohannis sanctipauli monasterii cenobii ecclesie abbatis abbatie episcopus episcopi archiepiscopus monachus monachi sacerdos
sacerdotis presbiter diaconus leuita frater scripsit scripsi mescripsit quiscripsit scriptori scriptoris scriptum orateprome orapro quilegis lector
quicumque furatus fuerit anathema anathemasit maledictus benedictus pertineat uocatur nomenmeum nomeneius amen deogratias gratiasago finitolibro
explicit incipit laussit dominus domini domino dominum dominenostri ihesuchristi christus spiritus spiritussancti sanctus sancta sancti sanctorum
inprincipio innomine innominepatris etfilii paternoster auemaria secula seculorum misericordia miserere peccator peccata peccatis uirgo uirginis
mulier mulierem mulieris mulieres mulieribus femina feminam uiri uirum homines hominum puella coire coitus coitum concubitum concipere concipiat menstrua
menstruum matrix uulua uirga testiculos inimicus inimici inimicum amorem amore amicus demones demonium diabolus diabolum contra contradolorem adsanguinem
sanguis sanguinem sanguine scribe scribis scribere scribinomen caracteres medicina medicus medicamen uenenum aurum argentum mercurius sulphur lapidem
quando quoniam propter prepositio prepositionis interpretatio interrogatio responsio solutio questio questionem enigma secreta secretum
rodulfus robertus guillelmus willelmus iohannes iohannem petrus paulus martinus henricus hugonis stephanus bernardus odonis gerardus rainaldus albertus
theodericus fulbertus germanus benedictus nicolaus ludouicus karolus imperator regina
siquisfuratus siquisabstulerit abstulerit memento mementomei legentibus habitatores planeta planetarum saturnus septem numerus littera litteras
escript escripture monseigneur amour damoiselle nompareil gesundheit geschriben'''.split()
B = 1.6
CRIBS = sorted(set(c.replace('w', 'u').replace('j', 'i').replace('v', 'u') for c in CRIBS))
VK = os.environ.get('VKEY', 'bfkpx')  # VKEY=cglqy searches vowel+2
KEYS = {'vowel': VK, 'ctl dghqz': 'dghqz', 'ctl cglqr': 'cglqr'}
if not os.environ.get('CONTROLS'): KEYS = {'vowel': VK}
# what the reader confuses: read letter for written letter
CHEAP = dict(k='litrhb', x='rscny', f='setc', p='ob', b='hlo', c='et', t='c', n='umir', m='ni', r='snt', s='frl', d='clo', l='ib', g='s', h='bk', u='n', i='l', q='g', e='c', o='c', a='u', z='', y='x')


@njit(cache=True)
def rare(x, df, maxdf):
    """the text with every known word of 4+ letters blanked: GAP marks the place, so no phrase runs across it cheaply"""
    y = x.copy(); n = len(x); i = 0
    while i < n:
        if x[i] == 0 or x[i] == NL: i += 1; continue
        j = i
        while j < n and x[j] != 0 and x[j] != NL: j += 1
        if 4 <= j - i <= 24 and wdf(x, i, j, df) > maxdf:
            for q in range(i, j): y[q] = 0
            y[i] = GAP
        i = j
    return y


def costs():
    M = np.full((27, 27), 1.0, np.float32)
    for a, c in zip('aeiou', VK): M[IX[c], IX[a]] = 1.2     # a plain vowel in place of its cipher letter counts against
    for w, rs in CHEAP.items():
        for r in rs: M[IX[w], IX[r]] = 0.45                      # but k is so often read i that it does not
    for i in range(1, 24): M[i, i] = 0; M[i, OTHER] = 0.6; M[i, GAP] = 3
    return M


COST = costs()


@njit(cache=True)
def hot(x, hotc, vow, out, buf, end):
    """lines with a stretch of 9 letters holding 4+ cipher letters, 3+ of them different, and at most 2 vowels"""
    n = len(x); s = 0; m = 0; u = 0; w = np.zeros(9, np.uint8); P = np.zeros(100000, np.uint8)
    while s < n:
        e = s
        while e < n and x[e] != NL: e += 1
        q = 0; hit = False; l = 0; lo = 1 << 30; hi = -1
        for i in range(s, e):
            c = x[i]
            if c == 0: continue
            if l < len(P): P[l] = c; l += 1
            if c == GAP: q = 0; continue
            w[q % 9] = c; q += 1
            if q >= 6:
                a = 0; v = 0; seen = 0
                for z in range(min(q, 9)):
                    if hotc[w[z]]: a += 1; seen |= 1 << int(w[z])
                    v += vow[w[z]]
                d = 0
                while seen: d += seen & 1; seen >>= 1
                if a >= 3 and d >= 2 and v <= 2: hit = True; lo = min(lo, l - 1); hi = l - 1
        if hit:
            a = max(0, lo - 24); b = min(l, hi + 17)
            if m < len(out) and u + b - a <= len(buf):
                out[m, 0] = s; out[m, 1] = e
                buf[u:u + b - a] = P[a:b]; u += b - a; end[m] = u; m += 1
        s = e + 1
    return m


@njit(cache=True)
def fit(y, n, c, M):
    """least cost of the phrase c anywhere in y"""
    L = len(c); p = np.arange(L + 1).astype(np.float32) * np.float32(0.8); q = p.copy(); best = p[L]
    for i in range(n):
        q[0] = 0
        for j in range(1, L + 1):
            v = p[j - 1] + M[c[j - 1], y[i]]; a = p[j] + np.float32(0.55); b = q[j - 1] + np.float32(0.8)
            q[j] = min(v, a, b)
        if q[L] < best: best = q[L]
        p, q = q, p
    return best


@njit(cache=True)
def score(buf, end, m, C, C0, off, M, nv, B, res):
    """per line: best phrase, its cost in cipher, the cost of the same phrase in clear"""
    a = 0
    for h in range(m):
        y = buf[a:end[h]]; a = end[h]; g = -99.0; z = -1; c = 0.0
        for k in range(len(off) - 1):
            L = off[k + 1] - off[k]
            if nv[k] < 3: continue
            f = fit(y, len(y), C[off[k]:off[k + 1]], M)
            if L - B * f > g: g = L - B * f; z = k; c = f
        res[h, 0] = g; res[h, 1] = z; res[h, 2] = c
        res[h, 3] = fit(y, len(y), C0[off[z]:off[z + 1]], M) if g >= 4 else 0


def pack(words):
    off = np.cumsum([0] + [len(w) for w in words]); return np.array([IX[c] for w in words for c in w], np.uint8), off


PLAIN = pack(CRIBS); ENC = {n: pack([w.translate(str.maketrans('aeiou', v)) for w in CRIBS]) for n, v in KEYS.items()}
NV = np.array([sum(c in 'aeiou' for c in w) for w in CRIBS])


def mask(s):
    a = np.zeros(27, np.uint8)
    for c in s: a[IX[c]] = 1
    return a


def book(o, j, df, out, buf, end, res):
    R = []; n = 0
    for part in ('text', 'margins'):
        t = j.get(part) or ''
        if not t: continue
        x = rare(core.enc(t), df, 5); nl = np.flatnonzero(x == NL)
        for name, v in KEYS.items():
            m = hot(x, mask(v), mask('aeiou'), out, buf, end); n += m
            score(buf, end, m, ENC[name][0], PLAIN[0], PLAIN[1], COST, NV, B, res)
            for h in np.flatnonzero((res[:m, 0] >= 4) & (res[:m, 3] > res[:m, 2])).tolist():
                s, e = out[h].tolist()
                R.append((round(float(res[h, 0]), 2), name, o, j.get('shelfmark', ''), j.get('notBefore', ''), part, int(np.searchsorted(nl, s)), CRIBS[int(res[h, 1])], round(float(res[h, 2]), 2), t[s:e]))
    return R, n


def work(a):
    path, vd, lo, hi, only = a; df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); R = []; n = 0
    W = (np.zeros((300000, 2), np.int64), np.zeros(9000000, np.uint8), np.zeros(300000, np.int64), np.zeros((300000, 4), np.float32))
    with open(path, 'rb') as f:
        if only is not None:
            for o in only:
                f.seek(o); r, k = book(o, json.loads(f.readline()), df, *W); R += r; n += k
            return R, n
        if lo: f.seek(lo - 1); f.readline()
        while f.tell() < hi:
            o = f.tell()
            try: j = json.loads(f.readline())
            except ValueError: continue
            r, k = book(o, j, df, *W); R += r; n += k
    return R, n


if __name__ == '__main__':
    path, vd, of = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 4; t0 = time.time(); size = os.path.getsize(path); N = n * 8
    J = [(path, vd, 0, 0, [int(o) for o in sys.argv[5].split(',')])] if len(sys.argv) > 5 else [(path, vd, size * i // N, size * (i + 1) // N, None) for i in range(N)]
    if os.environ.get('SAMPLE'): J = J[::int(os.environ['SAMPLE'])]
    with Pool(min(n, len(J))) as p: Q = p.map(work, J, chunksize=1)
    R = sorted(sum((q[0] for q in Q), []), key=lambda r: -r[0])
    with open(of, 'w', encoding='utf8') as f:
        for r in R: f.write('\t'.join(str(c).replace('\t', ' ').replace('\n', ' ') for c in r) + '\n')
    print(os.path.basename(path), sum(q[1] for q in Q), 'lines compared', len(R), 'rows', {k: [sum(r[1] == k and r[0] >= g for r in R) for g in (4, 5, 6, 7, 8)] for k in KEYS}, round(time.time() - t0), 's')

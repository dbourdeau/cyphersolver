"""build_lm.py : word trigram model (interpolated Kneser-Ney) on the output of prep_corpus.py, laid out so that all words can be scored for one gap at once.

The models of lang/ are letter n-grams; a code of whole words needs words. Files in CORPUS_DIR/lm/ (about 1 GB of .npy, shared by the solver processes):
  R[b,w]   = log P2(w|b) + log g3(b,w)      row to add for the left neighbour b
  C[d,w]   = log P2(d|w) + log g3(w,d)      row to add for the right neighbour d
  LP[a,b]  = log P2(b|a);  BO[a,b] = log g3(a,b)
  T1 (a,b)->w, T2 (a,c)->w, T3 (b,c)->w     sparse corrections  log P3(c|a,b) - (BO[a,b] + LP[b,c])
usage: build_lm.py [V] [split-share]
"""
import sys, os, json, glob, re, random, collections, tempfile, time
import numpy as np
CORPUS = os.environ.get('CORPUS_DIR') or os.path.join(tempfile.gettempdir(), 'villena1516_corpus')
CL = os.path.join(CORPUS, 'clean'); LM = os.path.join(CORPUS, 'lm')
V = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
PSPLIT = float(sys.argv[2]) if len(sys.argv) > 2 else 0.65
CORE = {'correspondenciad00gm', 'cartasdelcardena00jime', 'cartasdelossecre00jime', 'documentosescogi00alba', 'memoriasparalah00villgoog',
        'memorialhistri35realuoft', 'memorialhistri36realuoft', 'memorialhistri37realuoft', 'memorialhistri38realuoft', 'memorialhistri39realuoft'}
# held out for the control experiments: contiguous stretches of letters, never seen by the model
HOLD = {'cartasdelossecre00jime': (560, 660), 'correspondenciad00gm': (2600, 2700), 'memorialhistri37realuoft': (1500, 1600)}
SPL = {'porque': 'por que', 'aunque': 'aun que', 'del': 'de el', 'al': 'a el', 'sino': 'si no', 'conmigo': 'con migo',
       '@VSENORIA': 'uuestra senoria', '@VALTEZA': 'uuestra alteza', '@VMAGESTAD': 'uuestra maiestad', '@VMERCED': 'uuestra merzed',
       '@SALTEZA': 'su alteza', '@SALTEZAS': 'sus altezas', '@SMAGESTAD': 'su maiestad', '@SSENORIA': 'su senoria'}
ENC = re.compile(r'^(.{2,}(?:ar|er|ir|ando|iendo))(me|te|se|le|lo|la|los|las|les|nos|os)$')

def split_tok(t):
    c = '^' if t[0] == '^' else ''; w = t.lstrip('^')
    if w in SPL: return SPL[w].split()
    if not c:
        m = ENC.match(w)
        if m and m.group(1) in VERBS: return [m.group(1), m.group(2)]
    return [t]

t0 = time.time(); rng = random.Random(5)
docs = {}
for f in sorted(glob.glob(os.path.join(CL, '*.txt'))):
    docs[os.path.basename(f)[:-4]] = [l.split() for l in open(f, encoding='utf-8')]
low = collections.Counter(); cap = collections.Counter()
for d in docs.values():
    for l in d:
        for t in l: (cap if t[0] == '^' else low)[t.lstrip('^')] += 1
VERBS = {w for w, c in low.items() if c >= 5 and re.search(r'(ar|er|ir|ando|iendo)$', w)}
NAME = {w for w in cap if cap[w] / (cap[w] + low[w]) > .7 and cap[w] + low[w] < 500}
def lab(t):
    w = t.lstrip('^')
    if w in NAME or (t[0] == '^' and low[w] < 3): return '<name>'
    return w

def stream(l, split):
    out = []
    for t in l:
        for x in (split_tok(t) if split else [t]):
            y = lab(x)
            if y == '<name>' and out and out[-1] == '<name>': continue     # a name is one item whatever its length
            out.append(y)
    return out

train = []; hold = {}
for name, d in docs.items():
    lo, hi = HOLD.get(name, (0, 0))
    if hi: hold[name] = [t for l in d[lo:hi] for t in l]
    keep = d[:lo] + d[hi:] if hi else d
    # letters by the same hands count twice: once in each spelling habit (contracted / split)
    for i in range(0, len(keep), 40):
        blk = [t for l in keep[i:i + 40] for t in l]
        if name in CORE: train += [stream(blk, True), stream(blk, False)]
        else: train.append(stream(blk, rng.random() < PSPLIT))
cnt = collections.Counter(t for s in train for t in s)
SPEC = ['<unk>', '<name>', '<num>']
vocab = SPEC + [w for w, c in cnt.most_common(V + 10) if w not in SPEC][:V - len(SPEC)]
idx = {w: i for i, w in enumerate(vocab)}
arr = np.concatenate([np.array([idx.get(t, 0) for t in s] + [0], dtype=np.int64) for s in train])
N = len(arr); print('training tokens', N, 'vocab', len(vocab), 'unk share', round(float((arr == 0).mean()), 3), 'names', len(NAME), round(time.time() - t0, 1), 's')

# ---- Kneser-Ney
tri = arr[:-2] * V * V + arr[1:-1] * V + arr[2:]
k3, n3 = np.unique(tri, return_counts=True)
a3, b3, c3 = k3 // (V * V), (k3 // V) % V, k3 % V
D3, D2 = 0.85, 0.80
ab = a3 * V + b3
u, inv = np.unique(ab, return_inverse=True)
Nab = np.bincount(inv, weights=n3); Tab = np.bincount(inv)
g3 = D3 * Tab / Nab
kbc, nbc = np.unique(b3 * V + c3, return_counts=True)            # continuation counts N1+(.bc)
bb, cc = kbc // V, kbc % V
Nb = np.bincount(bb, weights=nbc, minlength=V); Tb = np.bincount(bb, minlength=V)
Nc = np.bincount(cc, weights=nbc, minlength=V)
P1 = (Nc + 0.5) / (Nc.sum() + 0.5 * V)
g2 = np.where(Nb > 0, D2 * Tb / np.maximum(Nb, 1), 1.0)
P2 = (g2[:, None] * P1[None, :]).astype(np.float32)
P2[bb, cc] += ((nbc - D2) / Nb[bb]).astype(np.float32)
LP = np.log(P2); BO = np.zeros((V, V), dtype=np.float32); BO[u // V, u % V] = np.log(g3)
p3 = (n3 - D3) / Nab[inv] + g3[inv] * P2[b3, c3]
dl = (np.log(p3) - (BO[a3, b3] + LP[b3, c3])).astype(np.float32)
print('trigrams', len(k3), 'delta mean', dl.mean().round(2), round(time.time() - t0, 1), 's')

os.makedirs(LM, exist_ok=True)
def csr(row, col, val, name):
    o = np.argsort(row * V + col, kind='stable'); row, col, val = row[o], col[o], val[o]
    ptr = np.zeros(V * V + 1, dtype=np.int32); np.add.at(ptr, row + 1, 1); ptr = np.cumsum(ptr, dtype=np.int64).astype(np.int32)
    np.save(f'{LM}/{name}_ptr.npy', ptr); np.save(f'{LM}/{name}_col.npy', col.astype(np.int16 if V < 32768 else np.int32)); np.save(f'{LM}/{name}_val.npy', val)
csr(a3 * V + b3, c3, dl, 'T1'); csr(a3 * V + c3, b3, dl, 'T2'); csr(b3 * V + c3, a3, dl, 'T3')
np.save(f'{LM}/LP.npy', LP); np.save(f'{LM}/BO.npy', BO); np.save(f'{LM}/R.npy', LP + BO); np.save(f'{LM}/C.npy', np.ascontiguousarray((LP + BO).T))
np.save(f'{LM}/P1.npy', np.log(P1).astype(np.float32))
json.dump(vocab, open(f'{LM}/vocab.json', 'w', encoding='utf-8'), ensure_ascii=False)
json.dump({n: {'joined': stream(s, False), 'split': stream(s, True)} for n, s in hold.items()}, open(f'{LM}/holdout.json', 'w', encoding='utf-8'), ensure_ascii=False)
tot = sum(cnt.values())
print('commonest words, all training text:', ' '.join(f'{w}:{c / tot:.2%}' for w, c in cnt.most_common(45)))
for n, s in hold.items():
    for kind in (False, True):
        st = stream(s, kind); q = collections.Counter(st)
        print(f'{n[:24]:24s} split={kind} {len(st)} tokens {len(q)} types |', ' '.join(f'{w}:{c / len(st):.1%}' for w, c in q.most_common(14)))
        x = np.array([idx.get(t, 0) for t in st]); a, b, c = x[:-2], x[1:-1], x[2:]
        base = BO[a, b] + LP[b, c]; kk = a * V * V + b * V + c; pos = np.searchsorted(k3, kk); pos[pos == len(k3)] = 0
        base = base + np.where(k3[pos] == kk, dl[pos], 0); print('      held-out perplexity', round(float(np.exp(-base.mean())), 1))
print(round(time.time() - t0, 1), 's')

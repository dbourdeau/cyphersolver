"""Shared pieces for the work2 swarm on the Hosius figures (hosius1560).

Data views of transcription.txt:
  runs('nom')   letter runs only: groups set off by points/colon/raised point/line end, split again at T-signs;
                the dotted code groups (<=3 figures, and 07683) and the T-signs are dropped as word codes.
  runs('groups') every group as printed (T-signs dropped), codes included as letters.
  runs('bare')  one run of all 149 plain figures (T-signs dropped), points and line ends ignored.
  runs('bareT') one run of all 157 figures (the T read as nothing, its figure kept).

Scoring (fixes the degenerate optimum of work/flexsolve.py):
  beam score  = sum ln P4(letter | 3 previous letters in the same run) + C_LEN per letter   (length-neutral)
                (first 3 letters of each run scored by the Latin unigram)
  final score = beam score - LAM * N * KL(letter freqs of the output || Latin letter freqs)
                - REP * (number of letters equal to the previous two)  (kills 'iiii', 'xxxx')
  reported per figure, plus the plain per-letter n-gram score of the output.
"""
import os, sys, re, math, random, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
import numpy as np
from lang import lm

C_LEN = 2.0
LAM = 1.0
REP = 3.0

_MODELS = {}
def model(name='la-letters', order=4):
    k = (name, order)
    if k in _MODELS: return _MODELS[k]
    M = lm.load(name, order=order, spaces=False)
    A, K = M.A, M.order
    LP = M.lp.reshape(-1, A).astype(np.float64)
    # unigram from the model's own corpus
    src = {'la-letters': 'la-latlib-letters', 'la': 'la-gutenberg'}.get(name)
    cnt = np.ones(A)
    path = os.path.join(ROOT, 'lang', 'corpora', (src or 'it-nunziature') + '.txt')
    if os.path.exists(path):
        t = lm.norm(open(path, encoding='utf-8', errors='replace').read()[:3_000_000], M.meta['norm'], False)
        for ch in t:
            i = M.index.get(ch)
            if i is not None: cnt[i] += 1
    U = cnt / cnt.sum()
    obj = dict(M=M, A=A, K=K, LP=LP, LPl=LP.tolist(), logU=np.log(U), logUl=np.log(U).tolist(), U=U,
               MOD=A ** (K - 1), alpha=M.alpha, name=name)
    _MODELS[k] = obj
    return obj

def lines():
    return [l.strip() for l in open(os.path.join(HERE, '..', 'transcription.txt'), encoding='utf-8')
            if l.strip() and not l.startswith('#')]

CODE_GROUPS = {'39', '76', '87', '28', '83', '67', '36', '61', '48', '026', '07683'}

def runs(view='nom'):
    L = lines()
    if view == 'bare':
        return [[int(c) for c in re.findall(r'(?<!T)\d', ''.join(L))]]
    if view == 'bareT':
        return [[int(c) for c in re.findall(r'\d', ''.join(L))]]
    out = []
    for l in L:
        for g in re.split(r'[.:\u00b7]', l):
            if not g: continue
            if view == 'nom' and g in CODE_GROUPS: continue
            for piece in re.split(r'T\d', g):
                if piece: out.append([int(c) for c in piece])
    return out

CTRL_BLOCK = 1   # 1 = figures shuffled; b > 1 = blocks of b figures shuffled (keeps short repeats such as 2830)
def shuffle_runs(R, rng):
    flat = [d for r in R for d in r]
    if CTRL_BLOCK > 1:
        bl = [flat[i:i + CTRL_BLOCK] for i in range(0, len(flat), CTRL_BLOCK)]; rng.shuffle(bl)
        flat = [d for b in bl for d in b]
    else:
        rng.shuffle(flat)
    it = iter(flat)
    return [[next(it) for _ in r] for r in R]

# ---------------------------------------------------------------- beam decoder
def beam_decode(R, optfun, LMd, B=16, join=False, want_text=False):
    """R: list of runs (lists of figures). optfun(run_index, run) -> list per position of [(len, letter|-1, cost)].
    Returns (beam score, text, nletters)."""
    A, K, MOD = LMd['A'], LMd['K'], LMd['MOD']
    LPl, logUl = LMd['LPl'], LMd['logUl']
    total = 0.0; texts = []; nlet = 0
    carry = None
    for ri, run in enumerate(R):
        opts = optfun(ri, run); n = len(run)
        start = carry if (join and carry) else {(0, 0): (0.0, '' if want_text else None)}
        layers = [dict() for _ in range(n + 1)]
        layers[0] = start
        for i in range(n):
            cur = layers[i]
            if not cur: continue
            if len(cur) > B:
                cur = dict(sorted(cur.items(), key=lambda kv: -kv[1][0])[:B])
            for (ln, x, cost) in opts[i]:
                j = i + ln
                if j > n: continue
                dst = layers[j]
                for (ctx, nf), (sc, txt) in cur.items():
                    if x < 0:
                        key = (ctx, nf); ns = sc + cost
                        nt = (txt + ('' if cost == 0 else '.')) if want_text else None
                    else:
                        if nf == K - 1: ns = sc + LPl[ctx][x] + C_LEN + cost
                        else: ns = sc + logUl[x] + C_LEN + cost
                        key = ((ctx * A + x) % MOD, min(nf + 1, K - 1))
                        nt = txt + LMd['alpha'][x] if want_text else None
                    o = dst.get(key)
                    if o is None or o[0] < ns: dst[key] = (ns, nt)
        end = layers[n]
        if not end:
            return -1e9, '', 0
        if join:
            carry = dict(sorted(end.items(), key=lambda kv: -kv[1][0])[:B])
            if ri == len(R) - 1:
                best = max(end.values(), key=lambda v: v[0]); return best[0], best[1] or '', 0
            if want_text: carry = {k: (v[0], v[1] + '|') for k, v in carry.items()}
        else:
            best = max(end.values(), key=lambda v: v[0])
            total += best[0]
            if want_text: texts.append(best[1])
    return total, '|'.join(texts), nlet

def final_score(beam_sc, text, LMd):
    """beam score minus frequency-prior and repeat penalties; text letters only."""
    letters = [LMd['M'].index[c] for c in text if c in LMd['M'].index]
    N = len(letters)
    if N == 0: return beam_sc - 50, 0, 0.0
    cnt = np.bincount(letters, minlength=LMd['A']).astype(float)
    p = cnt / N
    nz = p > 0
    kl = float(np.sum(p[nz] * (np.log(p[nz]) - LMd['logU'][nz])))
    rep = sum(1 for i in range(2, N) if letters[i] == letters[i - 1] == letters[i - 2])
    return beam_sc - LAM * N * kl - REP * rep, N, kl

def plain_per_letter(text, LMd):
    t = re.sub('[^a-z]', '', text)
    if len(t) < LMd['K'] + 1: return -9.0
    x = LMd['M'].encode(t)
    return float(LMd['M'].score_idx(x)) / max(1, len(x) - LMd['K'] + 1)

# ---------------------------------------------------------------- generic annealer
def anneal(R, system, LMd, restarts, iters, rng, B=16, join=False, T0=3.0):
    nfig = sum(len(r) for r in R)
    best = (-1e18, None, None)
    for r in range(restarts):
        key = system.random_key(rng)
        def evaluate(k, want=False):
            sc, txt, _ = beam_decode(R, lambda ri, run: system.opts(k, ri, run), LMd, B=B, join=join, want_text=True)
            f, N, kl = final_score(sc, txt, LMd)
            return f, txt
        cur, curt = evaluate(key)
        for it in range(iters):
            T = T0 * (1 - it / iters) + 0.05
            undo = system.mutate(key, rng)
            if undo is None: continue
            sc, txt = evaluate(key)
            if sc >= cur or rng.random() < math.exp((sc - cur) / T):
                cur, curt = sc, txt
            else:
                undo()
        if cur > best[0]:
            best = (cur, curt, system.describe(key))
    return best[0] / nfig, best[1], best[2]

def run_with_controls(name, R, system, LMd, restarts, iters, controls, seed, B=16, join=False, extra=None):
    rng = random.Random(seed)
    t0 = time.time()
    real, txt, kdesc = anneal(R, system, LMd, restarts, iters, rng, B=B, join=join)
    ctrl = []; ctxt = []
    for c in range(controls):
        Rs = shuffle_runs(R, random.Random(seed * 1000 + c))
        sc, t, _ = anneal(Rs, system, LMd, restarts, iters, rng, B=B, join=join)
        ctrl.append(round(sc, 3)); ctxt.append(t[:80])
    res = dict(run=name, model=LMd['name'], figures=sum(len(r) for r in R), restarts=restarts, iters=iters,
               real=round(real, 3), controls=sorted(ctrl), beats=bool(real > max(ctrl)),
               margin=round(real - max(ctrl), 3), plain_per_letter=round(plain_per_letter(txt, LMd), 3),
               text=txt, key=kdesc, control_texts=ctxt, secs=round(time.time() - t0), extra=extra or {})
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    with open(os.path.join(HERE, 'out', name + '.json'), 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, 'WORKLOG_swarm.md'), 'a', encoding='utf-8') as f:
        f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} {name}: model {LMd['name']}, {restarts}x{iters}, "
                f"real {res['real']}, controls {res['controls']}, beats={res['beats']} (margin {res['margin']}); "
                f"out: {txt[:100]}\n")
    print(json.dumps(res, ensure_ascii=False), flush=True)
    return res

# C03 — tests H1/H2 (one-part) + validation sur la page tenue à l'écart (p. 705). python3 -I analyze_h1.py
import random, re, os, statistics
random.seed(1714)
HERE = os.path.dirname(os.path.abspath(__file__))

def key(w, variant):
    w = w.lower().replace('j', 'i').replace('w', 'v')
    if variant == 'a':   # å ä -> a, ö -> o
        w = w.replace('å', 'a').replace('ä', 'a').replace('ö', 'o')
    else:                # å ä ö en fin d'alphabet
        w = w.replace('å', '{').replace('ä', '|').replace('ö', '}')
    return w

def ranks(xs):
    s = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0]*len(xs)
    for k, i in enumerate(s): r[i] = k
    return r

def spearman(a, b):
    ra, rb = ranks(a), ranks(b); n = len(a)
    d = sum((x-y)**2 for x, y in zip(ra, rb)); return 1 - 6*d/(n*(n*n-1))

pairs = []
for line in open(os.path.join(HERE, 'train_pairs.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    f = line.rstrip('\n').split('\t')
    if f[0].isdigit(): pairs.append((int(f[0]), f[1], f[2]))

def h1_test(sel, variant, label):
    nums = [g for g, v, n in sel]; ks = [key(v, variant) for g, v, n in sel]
    rho = spearman(nums, ks)
    null = []
    for _ in range(10000):
        sh = ks[:]; random.shuffle(sh); null.append(spearman(nums, sh))
    p = (sum(1 for x in null if x >= rho)+1)/(len(null)+1)
    inv = sum(1 for i in range(len(sel)) for j in range(i+1, len(sel))
              if (nums[i]-nums[j])*((ks[i] > ks[j]) - (ks[i] < ks[j])) < 0)
    print(f'{label} variante {variant}: n={len(sel)} rho={rho:.3f} p={p:.5f} '
          f'nul: moy={statistics.mean(null):.3f} max={max(null):.3f} ; paires inversées={inv}')
    return rho

hi_AB = [p for p in pairs if p[0] >= 450 and p[2] in 'AB']
lo = [p for p in pairs if p[0] < 450]
print('=== H1 (groupes >= 450, notes A+B, pages hors 705) ===')
best = None
for v in 'ab':
    r = h1_test(hi_AB, v, 'H1')
    if best is None or r > best[1]: best = (v, r)
V = best[0]; print(f'variante retenue (entraînement) : {V}')
print('=== H2 (groupes < 450, valeurs lettres/syllabes) ===')
h2 = [p for p in lo if p[1].isalpha()]
h1_test(h2, V, 'H2')

# positifs synthétiques
words = set()
for line in open(os.path.join(HERE, 'transcription_697-707.txt'), encoding='utf-8'):
    if line.startswith('T '):
        for w in re.findall(r'[A-Za-zåäöÅÄÖ]{2,}', line): words.add(w.lower())
words = sorted(words); n = len(hi_AB)
print(f'=== positifs synthétiques (lexique du clair : {len(words)} mots, n={n}) ===')
for q in (0.0, 0.15, 0.30):
    rs = []
    for _ in range(1000):
        ws = sorted(random.sample(words, n), key=lambda w: key(w, V))
        nums = sorted(random.sample(range(450, 1088), n))
        vals = ws[:]
        for i in range(n):
            if random.random() < q:
                j = min(n-1, max(0, i + random.choice((-1, 1)))); vals[i] = ws[j] if random.random() < .5 else random.choice(words)
        rs.append(spearman(nums, [key(x, V) for x in vals]))
    rs.sort(); print(f'bruit {int(q*100):2d} % : rho médiane={rs[500]:.3f}  [2,5 %={rs[25]:.3f} ; 97,5 %={rs[975]:.3f}]')

# validation p. 705
print('=== validation page tenue à l\'écart (p. 705) ===')
tab_hi = sorted((g, v) for g, v, n in pairs if g >= 450)
def interval(g):
    lo_ = max((x for x in tab_hi if x[0] < g), default=None)
    hi_ = min((x for x in tab_hi if x[0] > g), default=None)
    same = [x for x in tab_hi if x[0] == g]
    return lo_, hi_, same
items, spans = [], []
for line in open(os.path.join(HERE, 'holdout_705.tsv'), encoding='utf-8'):
    if line.startswith('#B'):
        f = line.rstrip('\n').split('\t'); spans.append(([int(x) for x in f[1].split()], f[2], f[3])); continue
    if line.startswith('#') or not line.strip(): continue
    f = line.rstrip('\n').split('\t'); items.append((int(f[0]), f[1], f[2]))
def score(its):
    ok = 0
    for g, w, _ in its:
        lo_, hi_, same = interval(g); k = key(w, V)
        if same: good = any(k.startswith(key(s[1], V)[:3]) or key(s[1], V).startswith(k[:3]) for s in same)
        else: good = (lo_ is None or key(lo_[1], V) <= k) and (hi_ is None or k <= key(hi_[1], V))
        ok += good
    return ok/len(its)
for g, w, l in items:
    lo_, hi_, same = interval(g); k = key(w, V)
    if same: verdict = 'IDENTIQUE à la table' if any(k.startswith(key(s[1], V)[:3]) or key(s[1], V).startswith(k[:3]) for s in same) else f'CONTREDIT table ({same[0][1]})'
    else:
        good = (lo_ is None or key(lo_[1], V) <= k) and (hi_ is None or k <= key(hi_[1], V))
        verdict = ('dans' if good else 'HORS') + ' [' + (f'{lo_[0]} {lo_[1]}' if lo_ else '—') + ' ; ' + (f'{hi_[0]} {hi_[1]}' if hi_ else '—') + ']'
    print(f'  {l:7s} {g:5d} Erlund « {w} » : {verdict}')
s = score(items)
ctrl = []
gs = [i[0] for i in items]
for _ in range(2000):
    sh = gs[:]; random.shuffle(sh); ctrl.append(score([(sh[k], items[k][1], items[k][2]) for k in range(len(items))]))
print(f'score (a) = {s:.3f} (n={len(items)}) ; témoin permuté : moy={statistics.mean(ctrl):.3f}, 97,5 %={sorted(ctrl)[int(.975*len(ctrl))]:.3f}')
low = {g: v for g, v, n in pairs if g < 450}
tot = good = 0
for span, w, l in spans:
    dec = ''.join(low.get(g, '?'*0) or '' for g in span)
    known = all(g in low for g in span)
    print(f'  (b) {l} {span} attendu « {w} » décodé « {"".join(low.get(g, "‹"+str(g)+"›") for g in span)} »')
    for g in span:
        pass
    if known:
        tot += len(w); good += sum(1 for a, b in zip(dec, w) if a == b) if len(dec) == len(w) else 0
print(f'score (b) = {good}/{tot} lettres (empans entièrement connus)')
# témoin (b) : table décalée
keys_ = sorted(low); shifted = {keys_[i]: low[keys_[(i+1) % len(keys_)]] for i in range(len(keys_))}
tg = 0
for span, w, l in spans:
    if all(g in low for g in span):
        d = ''.join(shifted[g] for g in span); tg += sum(1 for a, b in zip(d, w) if a == b) if len(d) == len(w) else 0
print(f'témoin (b) table décalée = {tg}/{tot}')

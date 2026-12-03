"""Route 1 (2 Dec 2026): do the signs of 1r.2 belong to an alphabet used by another cipher of LJS 51?
Embeds the reviewed 1r.2 crops with the shapes CNN and compares sign prototypes with every other cipher's signs.
Run from the main checkout: python <this file>"""
import json, sys, numpy as np, collections, torch, random
from PIL import Image
sys.path.insert(0, 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/shapes')
import crop
from train import Net, embed
O = 'C:/Users/dbour/cypher/output/ljs51/'
T = 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/'
idx = json.load(open(O + 'signs_v3/0006/index.json', encoding='utf8'))
files = {(r['line'], r['pos']): r['file'] for r in idx if r['kind'] == 'sign'}
K = json.load(open(T + 'keys_eye/1r.2.json', encoding='utf8'))
key = {s: max(v, key=v.get) for s, v in K['key'].items()}
X = []; labs = []; ids = []
for k, v in K['cipher_lines'].items():
    l = int(k.split('.')[1])
    for p, lab in enumerate([t for t in v.split() if t != '|'], 1):
        a = 1 - np.asarray(Image.open(O + 'signs_v3/0006/' + files[(l, p)]).convert('L'), np.float32) / 255
        r = crop.norm(a)
        if r is None: print('no ink', l, p, lab); continue
        X.append(np.asarray(r[0], np.float32) / 255); labs.append(lab); ids.append('%d.%d' % (l, p))
net = Net(); net.load_state_dict(torch.load(O + 'shapes/cnn.pt')); 
F1 = embed(net, torch.from_numpy(np.stack(X)).unsqueeze(1))
F1 = F1 / np.linalg.norm(F1, axis=1, keepdims=True)
P1 = {}
for lab in dict.fromkeys(labs):
    v = F1[[i for i, x in enumerate(labs) if x == lab]].mean(0); P1[lab] = v / np.linalg.norm(v)
occ = json.load(open(O + 'shapes/occ.json', encoding='utf8')); F = np.load(O + 'shapes/feat_cnn.npy')
F = F / np.linalg.norm(F, axis=1, keepdims=True)
G = collections.defaultdict(list)
for i, o in enumerate(occ):
    if o['cipher'] != '1r.2': G[o['cipher'], o['label']].append(i)
PR = {}; LT = {}
for (c, lab), ii in G.items():
    v = F[ii].mean(0); PR[c, lab] = v / np.linalg.norm(v)
    ls = [occ[i]['letter'] for i in ii if occ[i]['letter']]
    LT[c, lab] = collections.Counter(ls).most_common(1)[0][0] if ls else None
byc = collections.defaultdict(list)
for (c, lab) in PR: byc[c].append(lab)
THR = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
known = [s for s in P1 if s in key]; unknown = [s for s in P1 if s not in key]
def norml(x): return {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ئ': 'ي', 'ؤ': 'و'}.get(x, x)
rows = []
for c, ls in byc.items():
    M = np.stack([PR[c, l] for l in ls])
    used = set(); m = a = 0; det = []
    for s in known:
        sim = M @ P1[s]; j = int(sim.argmax())
        if sim[j] >= THR:
            m += 1; ok = LT[c, ls[j]] is not None and norml(LT[c, ls[j]]) == key[s]; a += ok
            det.append((s, key[s], ls[j], LT[c, ls[j]], round(float(sim[j]), 2)))
    un = []
    for s in unknown:
        sim = M @ P1[s]; j = int(sim.argmax())
        if sim[j] >= THR: un.append((s, ls[j], LT[c, ls[j]], round(float(sim[j]), 2)))
    rows.append((a, m, c, det, un))
rows.sort(key=lambda r: (-r[0], -r[1]))
print('threshold', THR, 'known signs', len(known), 'unknown', len(unknown))
tm = sum(r[1] for r in rows); ta = sum(r[0] for r in rows)
print('all ciphers: matched shape pairs', tm, 'same letter', ta, 'rate %.3f' % (ta / max(tm, 1)))
for a, m, c, det, un in rows[:12]:
    print(c, 'agree', a, 'of', m, 'shape matches;', ' '.join('%s=%s~%s:%s' % (d[0], d[1], d[2], d[3]) for d in det if d[3] and norml(d[3]) == d[1]))
    print('    unknown signs matched here:', ' '.join('%s~%s:%s(%.2f)' % u for u in un))
# corpus-wide votes for the unknown signs
print('--- unknown signs: letters of the nearest signs in all other ciphers')
allk = list(PR); M = np.stack([PR[k] for k in allk])
for s in unknown + known:
    sim = M @ P1[s]; o = np.argsort(-sim)[:400]
    v = collections.Counter(); n = 0
    for j in o:
        if sim[j] < THR + 0.1: break
        n += 1
        if LT[allk[j]]: v[norml(LT[allk[j]])] += 1
    print(s, key.get(s, '?'), 'n=%d' % n, v.most_common(6))
json.dump({'labs': labs, 'ids': ids}, open(T + 'solve_1r2/alphamatch_ids.json', 'w'))

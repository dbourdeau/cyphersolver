"""lm_service_small.py MODEL_DIR DIR : ranks the words that can stand in a gap. Runs on one GPU with transformers; used with BSC-LT/salamandra-7b.

It reads DIR/in/*.json (a list of requests) and writes DIR/ans/<same name>. A request is one of
  {"L": text before, "R": text after, "words": [...]}                                           -> {"s": [log P(word + R | L)], "top": [...]}
  {"L": ..., "R": ..., "p": punctuation after the word, "words": [...], "keep": 300, "must": i} -> {"n": words scored, "left": [...], "r": [[index, left score, full score], ...]}
The second kind ranks a whole vocabulary: (1) all words on the text before, as a tree of common beginnings, so that each beginning passes the model
once; (2) the best `keep` with 4 words after; (3) the best 50 of those with the whole text after. `must` keeps one word in the race to the end.
"""
import sys, json, time, os, glob, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
MD, D = sys.argv[1:3]; os.makedirs(D + '/in', exist_ok=True); os.makedirs(D + '/ans', exist_ok=True)
tok = AutoTokenizer.from_pretrained(MD); model = AutoModelForCausalLM.from_pretrained(MD, torch_dtype=torch.bfloat16, device_map='cuda', attn_implementation='sdpa').eval(); special = set(tok.all_special_ids)

def pieces(L, texts):
    """tokens of each text when it follows L: only the last word of L is tokenised again with it"""
    a = L.split(' ')[-1] or 'de'; k = tok(a, add_special_tokens=False).input_ids; n = len(k); out = []
    for t, e in zip(texts, tok([a + ' ' + t for t in texts], add_special_tokens=False).input_ids):
        out.append(e[n:] if e[:n] == k else tok(' ' + t, add_special_tokens=False).input_ids)
    return out

@torch.no_grad()
def start(L):
    pre = tok(L).input_ids[-320:]; o = model(torch.tensor([pre], device='cuda'), use_cache=True)
    return o.past_key_values, len(pre), torch.log_softmax(o.logits[0, -1].float(), -1)

@torch.no_grad()
def run(st0, seqs, budget=3072):
    past, n0, first = st0; res = [0.0] * len(seqs); i = 0; order = sorted(range(len(seqs)), key=lambda j: len(seqs[j]))
    while i < len(order):
        grp, tot = [], 0
        while i < len(order) and (not grp or tot + len(seqs[order[i]]) <= budget): grp.append(order[i]); tot += len(seqs[order[i]]); i += 1
        ids = torch.tensor([t for j in grp for t in seqs[j]], device='cuda'); seg = torch.tensor([g for g, j in enumerate(grp) for _ in seqs[j]], device='cuda')
        off = torch.cat([torch.arange(len(seqs[j])) for j in grp]).to('cuda'); N = len(ids)
        ok = (seg[:, None] == seg[None, :]) & (off[None, :] <= off[:, None]); M = torch.cat([torch.ones(N, n0, dtype=torch.bool, device='cuda'), ok], 1)
        mask = torch.zeros(N, n0 + N, device='cuda', dtype=torch.bfloat16).masked_fill(~M, torch.finfo(torch.bfloat16).min)[None, None]
        h = model.model(ids[None], attention_mask=mask, position_ids=(n0 + off)[None], past_key_values=past, use_cache=True, cache_position=torch.arange(n0, n0 + N, device='cuda')).last_hidden_state[0]
        past.crop(n0)
        lp = torch.zeros(N, device='cuda'); st = off == 0; lp[st] = first[ids[st]]; q = (~st).nonzero()[:, 0]
        for a in range(0, len(q), 1024):
            b = q[a:a + 1024]; lg = model.lm_head(h[b - 1]).float(); lp[b] = lg.gather(1, ids[b][:, None])[:, 0] - torch.logsumexp(lg, -1)
        s = torch.zeros(len(grp), device='cuda').index_add_(0, seg, lp).tolist()
        for g, j in enumerate(grp): res[j] = round(s[g], 3)
    return res

def plain(r):
    st = start(r['L']); s = run(st, pieces(r['L'], [(w + ' ' + r['R']).rstrip() for w in r['words']]))
    top = [tok.decode([t]).strip() for t in st[2].topk(60).indices.tolist() if t not in special]
    return {'s': s, 'top': [t for t in top if t.isalpha()]}

@torch.no_grad()
def trie(st0, P, cut=16.0, budget=3072):
    """log P(word | left text) of every word: each common beginning goes through the model once (tree attention mask); words whose first
    piece is more than `cut` nats below the best first piece are left out"""
    past, n0, first = st0; one = first[torch.tensor([p[0] for p in P], device='cuda')].tolist(); top = max(one); res = {}; fam = {}
    for j, p in enumerate(P):
        if one[j] < top - cut: continue
        if len(p) == 1: res[j] = one[j]
        else: fam.setdefault(p[0], []).append(j)
    packs = [[]]; size = 0
    for t, js in fam.items():
        n = len({tuple(P[j][:k]) for j in js for k in range(1, len(P[j]))})
        if size + n > budget and packs[-1]: packs.append([]); size = 0
        packs[-1] += js; size += n
    for js in packs:
        if not js: continue
        node = {}; ids = []; par = []; dep = []; ask = []
        for j in js:
            up = -1
            for k in range(1, len(P[j])):
                q = tuple(P[j][:k])
                if q not in node: node[q] = len(ids); ids.append(q[-1]); par.append(up); dep.append(k - 1)
                up = node[q]; ask.append((up, P[j][k], j))
        N = len(ids); A = torch.zeros(N, N, dtype=torch.bool); D_ = torch.tensor(dep); Pa = torch.tensor(par)
        for d in range(max(dep) + 1):
            i = (D_ == d).nonzero()[:, 0]
            if d: A[i] = A[Pa[i]]
            A[i, i] = True
        M = torch.cat([torch.ones(N, n0, dtype=torch.bool, device='cuda'), A.to('cuda')], 1)
        mask = torch.zeros(N, n0 + N, device='cuda', dtype=torch.bfloat16).masked_fill(~M, torch.finfo(torch.bfloat16).min)[None, None]
        h = model.model(torch.tensor([ids], device='cuda'), attention_mask=mask, position_ids=(n0 + D_.to('cuda'))[None], past_key_values=past, use_cache=True, cache_position=torch.arange(n0, n0 + N, device='cuda')).last_hidden_state[0]
        past.crop(n0); an = torch.tensor([x[0] for x in ask], device='cuda'); at = torch.tensor([x[1] for x in ask], device='cuda'); lp = torch.zeros(len(ask), device='cuda')
        for c in range(0, N, 1024):
            lg = model.lm_head(h[c:c + 1024]).float(); z = torch.logsumexp(lg, -1); q = ((an >= c) & (an < c + 1024)).nonzero()[:, 0]; lp[q] = lg[an[q] - c, at[q]] - z[an[q] - c]
        for j in js: res[j] = one[j]
        for (_, _, j), v in zip(ask, lp.tolist()): res[j] += v
    return res

def best(r):
    W = r['words']; K = r['keep']; st = start(r['L']); P = pieces(r['L'], W); s1 = trie(st, P)
    m = r.get('must', -1)
    if m >= 0 and m not in s1: s1[m] = run(st, [P[m]])[0]
    def right(k, R): return dict(zip(k, run(st, pieces(r['L'], [(W[j] + r.get('p', '') + ' ' + R).rstrip() for j in k]))))
    k = sorted(s1, key=lambda j: -s1[j])[:K]; near = ' '.join(r['R'].split()[:4])
    if m >= 0 and m not in k: k.append(m)
    sn = right(k, near); k2 = sorted(k, key=lambda j: -sn[j])[:r.get('last', 50)]
    if m >= 0 and m not in k2: k2.append(m)
    s2 = right(k2, r['R'])
    return {'n': len(s1), 'left': [[j, round(s1[j], 2)] for j in k], 'r': [[j, round(s1[j], 2), s2[j]] for j in k2]}

print('ready', flush=True); idle = time.time()
while time.time() - idle < 4 * 3600:                                # stops by itself after four idle hours
    fs = sorted(glob.glob(D + '/in/*.json'))
    if not fs: time.sleep(.15); continue
    f = fs[0]; idle = time.time()
    try: a = [best(r) if 'keep' in r else plain(r) for r in json.load(open(f, encoding='utf-8'))]
    except Exception as e: a = {'error': repr(e)}
    n = os.path.basename(f); json.dump(a, open(D + '/ans/.' + n, 'w', encoding='utf-8'), ensure_ascii=False); os.rename(D + '/ans/.' + n, D + '/ans/' + n); os.remove(f)
    print(n, len(a), round(time.time() - idle, 1), 's', flush=True)

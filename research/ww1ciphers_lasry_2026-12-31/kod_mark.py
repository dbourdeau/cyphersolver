"""After kod_apply.py: put in [ ] each further word where docs/_replay.py finds the reading off the key output unmarked."""
import json, re, sys
from multiprocessing import Pool
from kod_match import A, B, H, ROOT
from kod_apply import bracket
sys.path.insert(0, str(ROOT / 'docs'))
from _replay import compare
def bad(words, text): _, w, _, _ = compare('x', words, text, {}, False); return w['silent'] + w['dropped']
def job(a):
    t, doc, words, text = a; toks = text.split(); start = bad(words, text) if text else 0; n = start; done = []
    while n:
        best = None
        off = {r[3] for r in compare('x', words, ' '.join(toks), {}, False)[0] if r[4] == 'silent'}
        near = {j for i, k in enumerate(toks) if k in off for j in (i - 1, i, i + 1)} or set(range(len(toks)))
        for i, k in enumerate(toks):
            if i not in near: continue
            if '[' in k or ']' in k or not re.search(r'[^\W\d_]', k): continue
            m = bad(words, ' '.join(toks[:i] + [bracket(k)] + toks[i + 1:]))
            if best is None or m < best[0]: best = (m, i)
            if m == 0: break
        if best is None or best[0] >= n: break
        n, i = best; done.append(toks[i]); toks[i] = bracket(toks[i])
    return t, doc, start, n, done, ' '.join(toks)
if __name__ == '__main__':
    D = json.loads((H / 'kod_apply.json').read_text(encoding='utf-8')); jobs = []
    for t, M in (('kodst1920', A), ('kodst1920b', B)):
        rd = M.reading(); mech = dict(M.mechanical())
        jobs += [(t, d, mech[d], rd[d]) for tt, d in (k.split('/') for k in D['texts']) if tt == t]
    with Pool(6) as p: res = p.map(job, jobs, chunksize=1)
    P = {t: json.loads((ROOT / 'targets' / t / 'profile.json').read_text(encoding='utf-8')) for t in ('kodst1920', 'kodst1920b')}
    for t, doc, s, n, done, text in res:
        if not s: continue
        f = ROOT / 'targets' / t / 'texts' / f'{doc}_reading.md'; o = f.read_text(encoding='utf-8')
        m = re.search(r'^## Reading\n\n(.*?)(?=^## )', o, re.S | re.M)
        cur = m[1].split(); new = text.split()
        if len(cur) == len(new): text = ' '.join(c if '[' not in x or '[' in c else bracket(c) for c, x in zip(cur, new))
        f.write_text(o[:m.start(1)] + text + '\n\n' + o[m.end(1):], encoding='utf-8', newline='\n')
        w, h = A.count(text); x = [y for y in P[t]['outcome']['texts'] if y['doc'] == doc][0]
        print(t, doc, 'unmarked', s, '->', n, done, x['read_share'], '->', round((w - h) / w, 3)); x.update(cipher_words=w, holes=h, read_share=round((w - h) / w, 3))
    for t in P:
        q = ROOT / 'targets' / t / 'profile.json'; ind = len(re.match(r'\{\n( *)', q.read_text(encoding='utf-8'))[1])
        q.write_text(json.dumps(P[t], ensure_ascii=False, indent=ind) + '\n', encoding='utf-8', newline='\n')

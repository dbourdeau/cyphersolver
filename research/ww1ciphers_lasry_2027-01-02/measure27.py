"""Measure each fuller reading and new telegram under the read bar of README Conventions -> measure.json.

his_share   share of the words of his running text without a bracket, ellipsis or other mark of supply.
confirmed   sure words of his text whose letters all stand, in order and unbroken, in OUR mechanical decryption
            (outcome.texts[].decryption). Kod St I: each unit counts when our key.tsv has his value, or when the same value
            stands at the same frame number in two or more different telegrams of this list and the one of 31 December 2026.
The word rules and the letter folding are those of 2026-12-31/measure.py, which is imported."""
import collections, sys, multiprocessing
from common import *
sys.path.insert(1, str(OLD)); import measure as O   # the module of 31 December 2026
R = req(); M = inp('matched.json')
KOD = [x for x in R if 'record' in x and 'Kod St I' in x['record']['key']]
def G(x): return [dict(zip(('group', 'code value', 'reading', 'note'), g)) for g in x['record']['groups']]
def tel(x):
    m = re.search(r'\((?:No\. )?([^)]*\d[^)]*)\)', x['record']['title']); return m[1] if m else f"m{x['m']}"
for x in KOD:
    for g in G(x):
        u = g['code value']
        if re.fullmatch(r'\d{4}', u) and O.plain(g['reading']): O.occ[u][O.vn(g['reading'])].add(tel(x))
def kodstream(gs):
    out = []
    for g in gs:
        u = g['code value']
        if not re.fullmatch(r'\d{4}', u):
            if g['note'] == 'en clair': out.append(g['reading'])
            continue
        v = g['reading']; m = re.fullmatch(r'\^(\d)', v)
        if m and out: out[-1] = re.sub(r'[\[\]·.…]', '', out[-1])[:int(m[1])]; continue
        k = O.KEY.get(u, ('', ''))[0]; good = O.plain(v) and ((k and O.vn(k) == O.vn(v)) or len(O.occ[u][O.vn(v)]) >= 2)
        out.append(re.sub(r'[\[\]·.…]', '', v) if good else '#')
    return ' '.join(out)
def one(x):
    r = x['record']; ws = O.words(r.get('german') or ''); n = len(ws); s = sum(a[1] for a in ws); d = dict(words=n, sure=s, his_share=round(s / n, 3) if n else None)
    gs = [g for g in G(x) if g['note'] != 'en clair']; d['groups'] = len(gs); d['groups_read'] = sum(O.plain(g['reading']) for g in gs)
    ru = bool(re.search('[а-я]', r.get('german') or ''))
    if x in KOD: c = O.confirm(ws, kodstream(G(x)), False)
    else:
        v = M[x['no']]; c = None
        if v['folder'] and v['doc']:
            txt, t = O.ourtext(v['folder'], v['doc'])
            if t: d.update(state=t.get('state'), our_share=t.get('read_share'), our_words=t.get('cipher_words'), our_holes=t.get('holes'))
            c = O.confirm(ws, txt, ru) if txt else None
    if x in KOD and M[x['no']]['doc']:
        _, t = O.ourtext(M[x['no']]['folder'], M[x['no']]['doc'])
        if t: d.update(state=t.get('state'), our_share=t.get('read_share'), our_words=t.get('cipher_words'), our_holes=t.get('holes'))
    if c: d.update(confirmed=c[0], letters=c[1], conf_share=round(c[0] / n, 3), unconfirmed=c[2][:25])
    return x['no'], d
if __name__ == '__main__':
    Q = [x for x in R if 'record' in x]
    with multiprocessing.Pool(3) as p: res = dict(p.map(one, Q, chunksize=6))
    out('measure.json', res)
    f = lambda k, v: (k['kind'][:7], 'kod' if 'Kod St I' in k['record']['key'] else k['target'][:14] if k['kind'] != 'reading' else 'other', v.get('state') or '-', 'conf>=75' if (v.get('conf_share') or 0) >= .75 else 'conf>=40' if (v.get('conf_share') or 0) >= .4 else 'low' if 'conf_share' in v else 'none', 'his>=75' if (v['his_share'] or 0) >= .75 else 'his>=40' if (v['his_share'] or 0) >= .4 else 'his<40')
    for a, b in sorted(collections.Counter(f(x, res[x['no']]) for x in Q).items()): print(b, *a)

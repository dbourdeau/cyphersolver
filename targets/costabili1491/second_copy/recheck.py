"""After-the-fact check, not the hashed test: effect of arbitration.tsv on the key and on the V2998 score.
Run: python3 recheck.py   (reads ../test, writes only to a temporary folder)"""
import collections, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, '..', 'test')
rows = [l.split('\t') for l in open(os.path.join(HERE, 'arbitration.tsv'), encoding='utf-8') if l.startswith('V4065')]
at = lambda c: {int(r[1].split('/')[1]) for r in rows if r[4] in c and '/' in r[1] and r[3] != 'pur'}
train = open(os.path.join(T, 'train_v3005_r.txt'), encoding='utf-8').read().splitlines()
frozen = dict(l.split('\t')[:2] for l in open(os.path.join(T, 'key_v1b.tsv'), encoding='utf-8').read().splitlines()[1:])
def build(drop, starred=True):
    K = collections.defaultdict(collections.Counter); n = 0
    for i, l in enumerate(train, 1):
        if not l.strip() or l[0] == '#': continue
        c, p = l.strip().split(' = '); p = p.split()
        if '?' in p or i in drop or ('*' in p and not starred): continue
        n += 1
        for a, b in zip(c.split(), p): K[a][b] += 1
    return n, {k: v.most_common(1)[0][0] for k, v in K.items()}
for name, d, s in (('as hashed', set(), True), ('without S words', at('S'), True), ('without S and O words', at('SO'), True),
                   ('without S, O and * words', at('SO'), False)):
    n, k = build(d, s)
    print(f'{name}: {n} words, {len(k)} signs, changed {[x for x in k if k[x] != frozen[x]]}, no longer attested {[x for x in frozen if x not in k]}')
for name, new in (('reference as hashed', 'fare intendere'), ('reference as arbitrated', 'faci intendere')):
    with tempfile.TemporaryDirectory() as t:
        for f in ('key_v1b.tsv', 'measure.py', 'trans_v2998_blind.txt'): shutil.copy(os.path.join(T, f), t)
        r = open(os.path.join(T, 'ref_v2998.txt'), encoding='utf-8').read(); assert r.count('fare intendere') == 1
        open(os.path.join(t, 'ref_v2998.txt'), 'w', encoding='utf-8').write(r.replace('fare intendere', new))
        o = subprocess.run([sys.executable, 'measure.py', 'trans_v2998_blind.txt'], cwd=t, capture_output=True, text=True, check=True).stdout
        print(name + ':', o.strip().splitlines()[-1])

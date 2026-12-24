"""Decode the bare pages with the frozen key of 5 Dec 2026 (contributor_kvant/nyckel_full.tsv, unchanged).
Writes decode_frozen.txt: unvalued groups in [ ], nulls of the key as _, clear text in < >, marks kept as ' (ring) and " (two dots).
Control: the key's values are permuted among its codes 1000 times (seed 1). The letters model is a small one built here (order 3,
interpolated) from the clear Swedish of the same writers: the clear words of these pages and the T lines and glosses in
contributor_kvant/D/. The repository's sv-modern model was not used: its corpus could not be downloaded on this computer. Run from the repository root: python targets/hopken1735/verification_kubafracek/decode.py"""
import pathlib, re, random, statistics, math
from collections import Counter
H = pathlib.Path(__file__).resolve().parent
key = {}
for l in (H.parent / 'contributor_kvant/nyckel_full.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p = l.split('\t')
    if len(p) > 1 and p[1]: key[p[0]] = p[1]
lines = [l.split(' ', 2) for l in (H / 'blind_transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
def groups(text): return re.findall(r'(?<!\d)1\d{3}(?!\d)', re.sub(r'\[[^\]]*\]', ' ', text))
LET = {'A 3 March 1736': ('171R', '172L', '172R'), 'B 12/23 Feb 1738': ('364L', '364R', '365L', '365R', '370R', '371L', '371R', '372L')}
def norm(t): return re.sub(r'[^a-zåäö]', '', t.lower())
train = [norm(' '.join(re.findall(r'\[([^\]]*)\]', t))) for _, _, t in lines]
for f in sorted((H.parent / 'contributor_kvant/D').glob('*.tsv')):
    train += [norm(l.split('\t')[4]) for l in f.read_text(encoding='utf-8').splitlines()[1:] if l.count('\t') >= 4]
T = ''.join(train)
C = [Counter(T[i:i + n] for i in range(len(T) - n + 1)) for n in (1, 2, 3)]
def per_char(s):
    t = 0
    for i, c in enumerate(s):
        p = (C[0][c] + 1) / (len(T) + 30)
        for n in (1, 2):
            if i >= n:
                h = s[i - n:i]; d = C[n - 1][h]
                p = (C[n][h + c] + 5 * p) / (d + 5)
        t += math.log(p)
    return t / max(1, len(s))
def score(k, G): return per_char(''.join('' if k.get(g, '') == '<NULL>' else k.get(g, '') for g in G))
out = [f'# letters model trained on {len(T)} characters']
for name, pages in list(LET.items()) + [('both', sum(LET.values(), ()))]:
    G = [g for p, _, t in lines if p in pages for g in groups(t)]
    codes, vals = list(key), list(key.values()); rnd = random.Random(1); sh = []
    real = score(key, G)
    for _ in range(1000):
        rnd.shuffle(vals); sh.append(score(dict(zip(codes, vals)), G))
    mu, sd = statistics.mean(sh), statistics.pstdev(sh)
    cov = sum(g in key for g in G)
    un = sorted({g for g in G if g not in key})
    out.append(f'# {name}: groups {len(G)}, distinct {len(set(G))}, valued {cov} ({100*cov/len(G):.1f}%); real {real:.3f}, shuffles mean {mu:.3f} sd {sd:.3f} max {max(sh):.3f}, z = {(real-mu)/sd:+.2f}, real beats {sum(real>s for s in sh)} of 1000')
    out.append(f'#   not in the key ({len(un)}): ' + ' '.join(un))
for p, n, t in lines:
    o = []
    for piece in re.split(r'(\[[^\]]*\])', t):
        if piece.startswith('['): o.append('<' + piece[1:-1] + '>'); continue
        for w in piece.split():
            g = w[:4]; v = key.get(g, f'[{g}]'); v = '_' if v == '<NULL>' else v
            o.append(v + ("'" if '°' in w else '"' if '¨' in w else '') + (w[w.index('+'):] if '+' in w else ''))
    out.append(f'{p} {n} ' + ' '.join(o))
(H / 'decode_frozen.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(out))

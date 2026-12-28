"""Check values.tsv against ../key_1885.tsv and the shift law with ../../diaz1886/KEY_FROZEN.tsv, write decryption.txt.
Proposed values are not used: their groups stay as numbers."""
import pathlib, re
T = pathlib.Path(__file__).resolve().parent
tab = lambda p: dict(l.split('\t')[:2] for l in p.read_text(encoding='utf-8').splitlines() if l[:1].isdigit())
K85, K86 = tab(T.parent / 'key_1885.tsv'), tab(T.parent.parent / 'diaz1886' / 'KEY_FROZEN.tsv'); V = {}
for l in (T / 'values.tsv').read_text(encoding='utf-8').splitlines():
    if l[0] == '#': continue
    g, v, s, n = l.split('\t')
    if s == 'key_1885.tsv': assert K85[g] == v, (g, v, K85.get(g))
    elif s == 'shift': c = re.search(r'1886 table (\d+)', n)[1]; assert K86[c].split('/')[0].strip() == v, (g, c, K86.get(c)); assert int(g) - int(c) == {'c': 61, 'n': 626}.get(v[0], -50) if int(g) > 420 else int(c) - int(g) == 50
    else: assert g not in K85; continue
    V[g] = v
out = '# raw output of the values from the 1885 table and the shift law; a number in [ ] has no value there\n'
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[0] == '#' or '⟦' not in l: continue
    d, n, t = l.split('\t'); w = []
    for r in re.findall('⟦(.*?)⟧', t):
        r = re.sub(r'\{(\d+)\|\d+\}', r'\1', r); q = '+qs qs' if '+' in r else ''; r = r.split('+')[0]
        w.append('-'.join(V.get(g, f'[{g}]') for g in r.split('-')) + q)
    out += f'{d}\t{n}\t' + ' '.join(w) + '\n'
(T / 'decryption.txt').write_text(out, encoding='utf-8'); print(out, end='')

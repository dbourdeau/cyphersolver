"""Apply key.tsv to the five letters, nothing corrected. Standard library only.
    python decode.py            write decryption_NNN.txt
    python decode.py --check    compare with them, and compare the witnesses with their clear text"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda f: (H / f).read_text(encoding='utf-8')
K = {r.split('\t')[0]: r.split('\t')[1].replace('(null)', '') for r in rd('key.tsv').splitlines()[1:]}
def dec(ct): return ''.join('' if x.startswith('[del') else '?' if x.startswith('[unk') else K[x] for x in ct.split())
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
bad = 0
for d in ('196', '200', '202', '206', '211'):
    rows = [l.split('\t') for l in rd(f'transcription_{d}.txt').splitlines() if l and l[0] != '#']
    text = '# Output of the key, not corrected.\n' + '\n'.join(a + '\t' + dec(b) for a, b in rows) + '\n'; f = H / f'decryption_{d}.txt'
    if '--check' in sys.argv:
        same = f.read_text(encoding='utf-8') == text; bad += not same; print(d, 'same' if same else 'DIFFERS')
    else: f.write_text(text, encoding='utf-8', newline='\n')
if '--check' in sys.argv:
    t = {}
    for l in rd('witnesses.txt').splitlines():
        if l[0] == '#': continue
        a, ct, ref = l.split('\t'); x = dec(ct).replace('S.Lo', 'slo').replace('v', 'u'); y = ref.replace('v', 'u')
        e, n = t.get(a.split()[0], (0, 0)); t[a.split()[0]] = (e + lev(x, y), n + len(y))
    for a, (e, n) in t.items(): print(a, f'{n - e} of {n} letters')
sys.exit(bad)

"""Rebuild decryption.txt and counts.json from the frozen files. Usage: python build.py"""
import re, json, pathlib
H = pathlib.Path(__file__).parent; F = H / 'verification/frozen'
rows = lambda n: [l.rstrip('\n').split('\t') for l in open(F / n, encoding='utf-8') if l.strip() and l[0] != '#']
L = {int(r[0]): r[1] for r in rows('cle-lettres.tsv')}
C = {int(r[0]): (r[1], r[2]) for r in rows('cle-codes.tsv')}
# spelled groups that do not give a clean word as written (scribal slip, doubtful figure, or a stray letter): holes
HOLES = {'94', '46.45.63.81.81.44.29', '26.44.70.42.37.81', '46.77.19.45', '97.82.87.77.44', '97.23.26.43.45.38',
         '74.81.90.93.26.87', '87.37.96.89.70.74.26.85', '26.36.62.90.97', '38.81.41.87.29', '60.44.49.44.38.4',
         '76.94.81.55', '97.38.77.88.5', '97', '63.82.64.36.13', '74.81.26', '76.84.28', '75.81.26.23', '20.38.67.81.77'}
n = {k: dict(spelled=0, spelled_sure=0, codes=0, codes_F=0, codes_P=0, codes_open=0, letters=0) for k in ('work', 'held_out')}
def run(text, k):
    def f(m):
        g = [x for x in m[1].split('.') if x]
        if not g: return m[0]
        d = n[k]
        if len(g) == 1 and int(g[0]) > 99:
            d['codes'] += 1; v, s = C.get(int(g[0]), (None, None))
            if s == 'F' and not m[2]: d['codes_F'] += 1; return f'[{g[0]}={v}]'
            if v: d['codes_P'] += 1; return f'[{g[0]}={v}?]'
            d['codes_open'] += 1; return f'[{g[0]}]'
        w = ''.join(L.get(int(x), '?') for x in g).replace('-', '')
        d['spelled'] += 1; d['letters'] += len(w); s = '.'.join(g) not in HOLES and not m[2]
        d['spelled_sure'] += s
        return f'<{w}>' if s else f'<{w}?>'
    return re.sub(r'\{([\d.]+)\}(\(\?\))?', f, text)
a = re.sub(r'\n@v0451 f\.222\n', '', open(F / 'transcription-travail.txt', encoding='utf-8').read())
a = '\n'.join(l for l in a.splitlines() if not l.startswith('#'))
out = '# Frozen key applied. <word> spelled in cipher; <word?> not clean; [code=value] strong; [code=value?] proposed (a hole); [code] open. ^ = clear ending.\n'
out += '## Views 445-507 (work set, the key comes from here)\n' + run(a, 'work') + '\n## Views 508-512 (held out, blind copy)\n' + run(open(F / 'copie-A.txt', encoding='utf-8').read(), 'held_out')
for d in n.values(): d['strict'] = f"{d['spelled_sure'] + d['codes_F']}/{d['spelled'] + d['codes']}"
s = sum(d['spelled_sure'] + d['codes_F'] for d in n.values()); t = sum(d['spelled'] + d['codes'] for d in n.values())
n['all'] = dict(sure=s, items=t, share=round(s / t, 4))
open(H / 'decryption.txt', 'w', encoding='utf-8', newline='\n').write(re.sub(r'[ \t]+\n', '\n', out.rstrip()) + '\n')
json.dump(n, open(H / 'counts.json', 'w', newline='\n'), indent=1); print(json.dumps(n, indent=1))

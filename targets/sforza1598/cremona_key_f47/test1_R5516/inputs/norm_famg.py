"""norm_famg.py : map G1's shape names to G2's (from both readers' notes), align per strip, report agreement and differences."""
import re, difflib, json
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        if ':' in l and not l.startswith('#'): k, v = l.split(':', 1); d[k.strip()] = v.strip()
    return d
G1 = load('blindG1/transcription_G1.txt')
try: G1.update(load('blindG1/transcription_G1_v2fix.txt'))
except FileNotFoundError: pass
G2 = load('blindG2/transcription_G2.txt')
MAP = {'{rho}': '{loop/}', "{sigma}'": "6'", '{sigma}': '6', 'q/': '9_', '8/': 'delta/', '{clover}': '{trefoil}', '{+dots}': "+'",
       '{F2}': '{vbars}', '{q3}': '{q;}', '{hook-b}': 'b -', '{o-}': 'theta', 'g': '9', 'R': 'k'}
def toks(s): return [t.split('|')[0].rstrip('?') for t in re.sub(r'<clear>.*?</clear>', ' ', s).split()]
agree = tot = 0; diffs = []; norm = {}
for k in G2:
    a = [MAP.get(t, t) for t in toks(G1.get(k, ''))]; b = toks(G2[k]); norm[k] = {'G1': a, 'G2': b}
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': agree += i2 - i1
        else: diffs.append((k, ' '.join(a[i1:i2]), ' '.join(b[j1:j2])))
    tot += max(len(a), len(b))
json.dump(norm, open('norm.json', 'w'), indent=0)
open('diffs.tsv', 'w').write(''.join('%d\t%s\t%s\t%s\n' % ((n,) + d) for n, d in enumerate(diffs)))
print('agree', agree, 'of', tot, round(agree / tot, 3), 'blocks', len(diffs))

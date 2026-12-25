"""C7/C8 held-out files (PROTOCOL_C7.md): the Constable's letter of 27 Mar 1675 (Mss/2414 ff. 135r-136r body, f. 136v
postscript) from 0327_cipher_settled.tsv against reader Z's translation (helper/Z_0327_translation.tsv): body = f. 137r l.2
"Por no" to f. 138r l.5 "despachos" (heading and "&c." left out); postscript = the words reader Z mapped to cipher
("que", "confiera ... Ronquillo", "maximas", "y que", "y no a las de Lira"). Token rules as the earlier Constable held-outs:
struck groups dropped, [lost]/?? -> ?, doubt marks dropped, j -> f, # -> sg_. Usage: python3 -I build_holdout_C7.py OUTDIR"""
import os, re, sys, unicodedata
def norm(s):
    s = re.sub(r'\[(large|struck)[^\]]*\]', '', s); s = re.sub(r'\[\.\.+\]', '', s)
    s = re.sub(r'V\[uestra\]\s*E\[xcelencia\]', ' ue ', s)
    s = s.replace('[', '').replace(']', '').replace('?', '').lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
def prep(t):
    if t in ('.', ',', ':', '=', '-', '.?', ',?') or t.startswith('#struck') or (t.startswith('~') and len(t) > 1 and t[1:].isdigit()): return None
    t = t.replace('?', '') if t != '??' else t
    if t in ('[lost]', '??', ''): return '?'
    t = {'j': 'f', 'to': '10', 'b': '6', '#paren': 'l'}.get(t, t)  # NAMING_RULE_jf.md, NAMING_C7.md
    return t.replace('#', 'sg_')
def toks(page_lines):
    out = []
    for l in open('0327_cipher_settled.tsv', encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit() or (f[0] + f[1], int(f[2])) not in page_lines: continue
        for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
            if t.startswith('{'): continue
            p = prep(t)
            if p: out.append(p)
    return out
body = [('138R', i) for i in range(2, 30)] + [('139L', i) for i in range(1, 30)] + [('139R', i) for i in range(1, 21)]
ps = [('140L', i) for i in range(18, 25)]
TR = {}
for l in open('../helper/Z_0327_translation.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 4 and f[2].isdigit(): TR[(f[0] + f[1], int(f[2]))] = f[3]
src = ' '.join(TR[('140R', i)] for i in range(2, 22)) + ' ' + ' '.join(TR[('141L', i)] for i in range(1, 23)) + ' ' + ' '.join(TR[('141R', i)] for i in range(1, 6))
src = src.replace('= ', '').replace('=', '')
src = src[:src.index('despachos') + len('despachos')]
ps_ref = 'que confiera sobre los negocios de estado con D[on] Pedro Ronquillo maximas y que y no à las de Lira'
h = toks(body) + ['|'] + toks(ps)
os.makedirs(sys.argv[1], exist_ok=True)
open(os.path.join(sys.argv[1], 'holdout_v7.txt'), 'w').write(' '.join(h) + '\n')
open(os.path.join(sys.argv[1], 'reference_v7.txt'), 'w').write(norm(src) + norm(ps_ref) + '\n')
open(os.path.join(sys.argv[1], 'reference_source_v7.txt'), 'w').write(src + '\n|\n' + ps_ref + '\n')
print(len(h) - 1, 'groups;', sum(t == '?' for t in h), 'lost;', len(norm(src) + norm(ps_ref)), 'reference letters')

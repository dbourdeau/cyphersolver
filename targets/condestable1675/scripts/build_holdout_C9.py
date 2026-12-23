"""C9 held-out files (PROTOCOL_C9.md): the Constable's letter of 17 Jun 1676 (Mss/2411 f. 83r-v) from 0617_cipher_settled.tsv
against reader U's transcription of the translation of the time (f. 81r): the words after the clear "escrive" (l.3) up to
"Conde de Medellin." (l.24), before the clear "Remitome". Token and text rules as C7 (build_holdout_C7.py): struck numerals
dropped, [lost]/?? -> ?, doubt marks dropped, j -> f, to -> 10, b -> 6, # -> sg_; reference lower case, accents and
non-letters removed, v -> u, j -> i, V[uestra] E[xcelencia] -> ue. Usage: python3 -I build_holdout_C9.py OUTDIR"""
import os, re, sys, unicodedata
def norm(s):
    s = re.sub(r'\[\.\.+\]', '', s)
    s = re.sub(r'V\[uestra\]\s*E\[xcelencia\]', ' ue ', s)
    s = s.replace('[', '').replace(']', '').replace('?', '').lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
def prep(t):
    if t in ('.', ',', ':', '=', '-', '.?', ',?', "'") or (t.startswith('~') and len(t) > 1 and t[1:].isdigit()): return None
    t = t.replace('?', '') if t != '??' else t
    if t in ('[lost]', '??', ''): return '?'
    t = {'j': 'f', 'to': '10', 'b': '6', '#paren': 'l', '(': 'l'}.get(t, t)
    return t.replace('#', 'sg_')
h = []
for l in open('0617_cipher_settled.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4 or not f[2].isdigit(): continue
    for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
        if t.startswith('{'): continue
        p = prep(t)
        if p: h.append(p)
TR = [l.rstrip('\n').split('\t') for l in open('../blind/helper_U/0617_translation.tsv', encoding='utf-8')][1:]
src = ' '.join(x[3] for x in TR if 3 <= int(x[2]) <= 24).replace('= ', '').replace('=', '')
src = src[src.index('escrive') + len('escrive'):]
src = src[:src.index('Medellin') + len('Medellin')]
os.makedirs(sys.argv[1], exist_ok=True)
open(os.path.join(sys.argv[1], 'holdout_v9.txt'), 'w').write(' '.join(h) + '\n')
open(os.path.join(sys.argv[1], 'reference_v9.txt'), 'w').write(norm(src) + '\n')
open(os.path.join(sys.argv[1], 'reference_source_v9.txt'), 'w').write(src.strip() + '\n')
print(len(h), 'groups;', sum(t == '?' for t in h), 'lost;', len(norm(src)), 'reference letters')

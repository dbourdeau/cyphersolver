"""M9/M10 held-out files (PROTOCOL_v9.md): cipher stretches of Monterrey's 23 Oct 1675 letter from 1023_cipher_settled.tsv
(f. 272r l.10-24 = image 272 R; f. 272v l.2-16 = image 273 L), and the reference from reader Z's translation
(helper/Z_1023_translation.tsv) f. 271r l.1 from "oyr" to l.13, then l.18 to f. 271v l.9 up to "Mecina", leaving out the
passages that are clear in the letter (reader Z's mapping, Z_1023_notes.md). Token rules as build_pairs_v5.py: struck groups
dropped, [lost]/?? -> ?, doubt marks dropped, p-shaped letter named g, # -> sg_. '|' separates the stretches.
Usage: python3 -I build_holdout_v9.py OUTDIR"""
import os, re, sys, unicodedata
def norm(s):
    s = re.sub(r'\[[^\]]*(sign|retouched)[^\]]*\]', '', s)
    s = re.sub(r'\[\.\.+\]', '', s)
    s = re.sub(r'V\[uestra\]\s*E\[xcelencia\]', ' ue ', s)
    s = s.replace('[', '').replace(']', '').replace('?', '').lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
def prep(t):
    if t in ('.', ',', '=', '-', '.?', ',?') or t.startswith('#struck') or (t.startswith('~') and t != '~z'): return None
    t = t.replace('?', '') if t != '??' else t
    if t in ('[lost]', '??', ''): return '?'
    if re.fullmatch(r'p[a-z]+', t): t = 'g' + t[1:]
    return t.replace('#', 'sg_')
def toks(img, a, b):
    out = []
    for l in open('1023_cipher_settled.tsv', encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or f[0] != img or not f[2].isdigit() or not a <= int(f[2]) <= b: continue
        for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
            if t.startswith('{'): continue
            p = prep(t)
            if p: out.append(p)
    return out
TR = {}
for l in open('../helper/Z_1023_translation.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 4 and f[2].isdigit() and f[1] == ('R' if f[0] == '271' else 'L'): TR[(f[0], int(f[2]))] = f[3]
s1 = ' '.join(TR[('271', i)] for i in range(1, 14)); s1 = s1[s1.index('oyr'):]
s2 = ' '.join(TR[('271', i)] for i in range(18, 24)) + ' ' + ' '.join(TR[('272', i)] for i in range(1, 10)); s2 = s2[:s2.index('Mecina') + len('Mecina')]
h = toks('272', 10, 24) + ['|'] + toks('273', 2, 16)
os.makedirs(sys.argv[1], exist_ok=True)
open(os.path.join(sys.argv[1], 'holdout_v9.txt'), 'w').write(' '.join(h) + '\n')
open(os.path.join(sys.argv[1], 'reference_v9.txt'), 'w').write(norm(s1.replace('= ', '')) + norm(s2.replace('= ', '')) + '\n')
open(os.path.join(sys.argv[1], 'reference_source_v9.txt'), 'w').write(s1 + '\n|\n' + s2 + '\n')
print(len(h) - 1, 'groups;', sum(t == '?' for t in h), 'lost;', len(norm(s1) + norm(s2)), 'reference letters')

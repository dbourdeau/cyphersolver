"""Key v4 alignment input for monterrey1675 = key_build/pairs_v3.json + the M3/M4 marginal clear of 8 May 1675
(verification/holdout_v3.txt against reference_v3.txt, breaks dropped) + the cipher stretches of 11 Sep and 9 Oct 1675
(transcription/*_cipher_settled.tsv) against the contemporary copies (copy_stretches.txt, normalised as
verification/prep_reference.py does). A group lost at the gutter becomes a unique token LOST_n (it may take letters
but never enters the key). Run from the target folder: python3 -I build_pairs_v4.py COPY_STRETCHES OUTDIR"""
import json, os, re, sys, unicodedata
def norm(s):
    s = re.sub(r'\[\.\.+\]', '', s)
    s = re.sub(r'V\s*\[?u?e?s?t?r?a?\]?\s*\.?\s*E\s*\[?x?c?e?l?e?n?c?i?a?\]?\.?(?=\W|$)', ' ue ', s)
    s = s.replace('[', '').replace(']', '').replace('?', '').lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
def prep(t):
    if t in ('.', ',', '=', '-'): return None
    t = t.replace('?', '') if t != '??' else t
    if t in ('[lost]', '??', ''): return '?'
    if t == '0': t = 'o'
    return t.replace('#', 'sg_')
def lines(letter):
    out = []
    for l in open(f'transcription/{letter}_cipher_settled.tsv', encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4: continue
        out.append((f'{f[0]}{f[1]}{f[2]}', [t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{')]))
    return out
blocks = []
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#'): continue
    if l.startswith('@'):
        _, let, a, b = l.split(); blocks.append([let, a, b, ''])
    elif blocks: blocks[-1][3] += ' ' + l.strip()
pairs = json.load(open('key_build/pairs_v3.json'))
toks = [x for x in open('verification/holdout_v3.txt').read().split() if x not in ('|', '?')]
pairs.append({'tokens': toks, 'plain': open('verification/reference_v3.txt').read().strip(), 'src': '0508 f.139v (M3/M4)'})
nlost = 0
for let, a, b, txt in blocks:
    L = lines(let); ids = [x[0] for x in L]
    seg = L[ids.index(a):ids.index(b) + 1]
    tk = []
    for _, ts in seg:
        for t in ts:
            p = prep(t)
            if p is None: continue
            if p == '?': nlost += 1; p = f'LOST_{nlost}'
            tk.append(p)
    pairs.append({'tokens': tk, 'plain': norm(txt), 'src': f'{let} {a}-{b}'})
os.makedirs(sys.argv[2], exist_ok=True)
json.dump(pairs, open(os.path.join(sys.argv[2], 'pairs_v4.json'), 'w'))
print('pairs', [(p.get('src', 'v3'), len(p['tokens']), len(p['plain'])) for p in pairs])

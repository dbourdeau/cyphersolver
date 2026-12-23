"""Place the contemporary copy's words on the cipher lines of the signed letter, using the key v4 Viterbi alignment of
each stretch (v4/em_v4_viterbi.tsv; pairs 8-12 = the blocks of copy_stretches.txt in order). A word goes to the line
where its first letter falls. Writes copy_lines.tsv: letter, line, copy words (original spelling), key v3 decode of the
line's groups (frozen 6 Dec, never trained on the copies). Run from the target folder: python3 -I scripts/copy_lines.py"""
import re, sys, unicodedata
T = sys.argv[1] if len(sys.argv) > 1 else "."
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
k3 = {}
for l in open(f'{T}/verification/key_v3.tsv'):
    if l.startswith('#') or not l.strip(): continue
    c, v = (l.rstrip('\n').split('\t') + [''])[:2]; k3[c] = v
blocks = []
for l in open('key_build/v4/copy_stretches.txt', encoding='utf-8'):
    if l.startswith('#'): continue
    if l.startswith('@'): _, let, a, b = l.split(); blocks.append([let, a, b, ''])
    elif blocks: blocks[-1][3] += ' ' + l.strip()
vit = {}
for l in open('key_build/v4/em_v4_viterbi.tsv'):
    f = l.rstrip('\n').split('\t'); vit.setdefault(int(f[2]), []).append((f[0], f[1], int(f[4])))
out = open('reading/copy_lines.tsv', 'w')
out.write('letter\tline\tcopy_words\tkeyv3_decode\n')
for bi, (let, a, b, txt) in enumerate(blocks):
    pid = 8 + bi
    L = []
    for l in open(f'{T}/transcription/{let}_cipher_settled.tsv', encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4: continue
        L.append((f'{f[0]}{f[1]}{f[2]}', [p for p in (prep(t) for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{')) if p]))
    ids = [x[0] for x in L]; seg = L[ids.index(a):ids.index(b) + 1]
    V = vit[pid]; vi = 0; line_start = []  # letter offset where each line begins
    for lid, toks in seg:
        start = V[vi][2] if vi < len(V) else None
        line_start.append((lid, start, toks)); vi += len(toks)
    # words with their letter offsets
    words = []; pos = 0
    for w in txt.split():
        n = len(norm(w)); words.append((w, pos)); pos += n
    starts = [s for _, s, _ in line_start]
    for i, (lid, s, toks) in enumerate(line_start):
        e = starts[i + 1] if i + 1 < len(starts) else 10**9
        ws = [w for w, p in words if s <= p < e]
        dec = ' '.join(k3.get(t, f'[{t}]') if not t.startswith('?') else '[lost]' for t in toks)
        out.write(f'{let}\t{lid}\t{" ".join(ws)}\t{dec}\n')
print('ok')

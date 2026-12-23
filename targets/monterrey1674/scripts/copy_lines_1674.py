"""Place the words of a clear of the time on the lines of a monterrey1674 cipher letter, using a Viterbi alignment
(em_viterbi.tsv: token, segment, pair, index, letter offset). The clear's words are kept exactly as scripts/letter_pair.py
keeps them (blocks of 3+ words matching the cipher letter's own clear passages are dropped). A word goes to the line where
its first letter falls. Writes TSV: line, clear words, decode of the line's groups under KEY.
Usage (from the target folder): python3 -I copy_lines_1674.py VITERBI PAIR_INDEX SETTLED.tsv CLEAR.tsv KEY.tsv OUT.tsv"""
import sys, re, difflib, unicodedata
V, PI, S, R, K, OUT = sys.argv[1:7]; PI = int(PI)
sys.path.insert(0, 'verification'); from prep_tokens import prep
VE = re.compile(r'V\s*\[?u?e?s?t?r?a?\]?\s*\.?\s*E\s*\[?x?c?e?l?e?n?c?i?a?\]?\.?(?=\W|$)')
def pre(s):
    s = re.sub(r'\[del:[^\]]*\]', '', s)
    s = re.sub(r'\[\.\.+\]', '', s); s = VE.sub(' ue ', s); s = re.sub(r'(?i)vuestra\s+excelencia', ' ue ', s)
    return s
def norm(s):
    s = s.replace('[', '').replace(']', '').replace('?', '').lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
key = {}
for l in open(K):
    if l.startswith('#') or not l.strip(): continue
    c, v = (l.rstrip('\n').split('\t') + [''])[:2]; key[c] = v
lines, clear = [], []
for l in open(S, encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4: continue
    tk = []
    for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
        if t.startswith('{'): clear.append(t[1:-1]); continue
        x = prep(t)
        if x and x not in ('|', '?'): tk.append(x)
    lines.append((f'{f[0]}{f[1]}{f[2]}', tk))
trans = ' '.join(l.rstrip('\n').split('\t')[3] for l in open(R, encoding='utf-8') if l.count('\t') >= 3)
trans = pre(re.sub(r'=\s+', '', trans))
tw = [w for w in trans.split() if norm(w)]; tn = [norm(w) for w in tw]
cw = [norm(w) for w in pre(' '.join(clear)).replace('[', '').replace(']', '').split() if norm(w)]
keep = [True] * len(tw)
for a, b, n in difflib.SequenceMatcher(None, tn, cw, autojunk=False).get_matching_blocks():
    if n >= 3:
        for i in range(a, a + n): keep[i] = False
words, pos = [], 0
for w, k in zip(tw, keep):
    if k: words.append((w, pos)); pos += len(norm(w))
vit = [l.rstrip('\n').split('\t') for l in open(V) if l.split('\t')[2] == str(PI)]
vi = 0; starts = []
for lid, tk in lines:
    if not tk: continue
    starts.append((lid, int(vit[vi][4]) if vi < len(vit) else 10**9, tk)); vi += len(tk)
assert vi == len(vit), (vi, len(vit))
with open(OUT, 'w') as o:
    o.write('line\tclear_words\tdecode\n')
    for i, (lid, s, tk) in enumerate(starts):
        e = starts[i + 1][1] if i + 1 < len(starts) else 10**9
        ws = [w for w, p in words if s <= p < e]
        o.write(f'{lid}\t{" ".join(ws)}\t{" ".join(key.get(t, "[" + t + "]") or "_" for t in tk)}\n')
print('words', len(words), 'lines', len(starts))

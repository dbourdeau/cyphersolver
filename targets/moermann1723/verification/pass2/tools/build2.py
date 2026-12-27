"""Builds transcription, raw decryption and reading of the second pass; checks that every number is used once; counts holes.
Run in the target folder: python3 verification/pass2/tools/build2.py   (writes next to it; overwrites its own output)"""
import re, collections, pathlib, sys
P = pathlib.Path('verification/pass2')
tsv = lambda f: [l.split('\t') for l in open(f, encoding='utf-8').read().splitlines()[1:] if l]
pub = {r[0]: r[1] for r in tsv('../mirandola1723/key.tsv')}
add = {r[0]: r[1] for r in tsv('key-additions-2.tsv')}
corr = dict(l.split('\t') for l in open(P/'corrections.tsv', encoding='utf-8').read().splitlines())
DISP = {'JKM': 'I.K.M.', 'boes': 'bös', 'eur churfuerstl drtl': 'E.C.D.', 'ihro drtl': 'I.Drtl.', 'dselbige': 'derselbige', 'luettich': 'Lüttich',
        'muenster': 'Münster', 'schoenborn': 'Schönborn', 'romreich': 'Röm.Reich', 'ti': 'ti'}
strips = {}
for l in open(P/'strips.tsv', encoding='utf-8'):
    if l[0] == 'b': s = l.split('\t'); strips[s[0]] = s[1] + (' left' if s[2] == 'G' else ' right')
lines = []
for l in open(P/'copies/d2.txt', encoding='utf-8'):
    m = re.match(r'((b\d\d)\.m?\d+):\s*(.*)', l)
    if m: lines.append((m[2], m[1], corr.get(m[1], m[3])))
def w8(t):                                   # the lying knot is 8, in the numbers only
    return ''.join(p if p.startswith('{') else re.sub(r'(?<![A-Za-z:\[])[\dw?]*\d[\dw?]*', lambda m: m[0].replace('w', '8'), p) for p in re.split(r'(\{[^}]*\})', t))
BAR = re.compile(r'\[barre:(?:\{[^}]*\}|\[[^\]]*\]|[^\]])*\]')
def nums(t):
    t = re.sub(r'\{[^}]*\}', ' ', BAR.sub(' ', t))
    return re.findall(r'(?<![\d_])\d+(?![\d_])', t)
tr, de, cur = [], [], None; have = collections.defaultdict(list)
for b, k, t in lines:
    t = w8(t)
    if b != cur: tr.append(f'\n# {b}, image {strips[b]}'); de.append(f'\n# {b}, image {strips[b]}'); cur = b
    show = BAR.sub('[struck]', t).replace('[ajout:', '[above:')
    tr.append(f'{k}: {show}'); n = nums(t); have[b] += n
    if n:
        s = re.sub(r'\{[^}]*\}', '{...}', show)
        s = re.sub(r'(?<![\w.])\d+', lambda m: pub.get(m[0], f'[{m[0]}]'), s); de.append(f'{k}: {s}')
head = '# Second pass, 49 strips of the full-size images. {...} = words in clear; [above:] = written between the lines; [struck] = struck out; # = the writer\'s insertion mark; ? = doubtful.\n'
(pathlib.Path('transcription')/'minutes-2.txt').write_text(head + '# Copy 2 with the places settled on the image (verification/pass2/settled.tsv, corrections.tsv); the lying knot is written 8.\n' + '\n'.join(tr) + '\n', encoding='utf-8')
(pathlib.Path('decryption')/'minutes-2.txt').write_text('# Unedited output of the key targets/mirandola1723/key.tsv, unchanged. [n] = number without value in that key. Values added here are NOT used.\n' + '\n'.join(de) + '\n', encoding='utf-8')
used = collections.defaultdict(list); out = []; doc = None; tot = collections.OrderedDict(); allw = []
def word(ns, doubt=False):
    s, strict, ext = '', True, True
    for n in ns:
        if n in add: v = add[n]; v = DISP.get(v, v); s += f'[{v}]' if n != '37' else f'[?{v}]'; strict = False
        elif n in pub: v = pub[n]; s += DISP.get(v, v)
        else: s += f'[{n}]'; strict = ext = False
    s = s.replace('][', ''); return s, strict, ext
for l in open(P/'sentences.txt', encoding='utf-8').read().splitlines():
    if l[0] == '@':
        doc, date, im = l[1:].split('|'); tot[doc] = dict(date=date, im=im, w=0, strict=0, ext=0, s=0, c=0, t=0, rows=[]); continue
    sid, g, e = l.split('|'); T = tot[doc]; hol = [0]
    for m in re.finditer(r'\{([\d ]+)\}', g): used[sid[:3]] += m[1].split()
    def rep(m):
        w, st, ex = word(m[3].split()); q = m[1] == '[?'
        T['w'] += 1; T['strict'] += st and not q; ok = ex and not q; T['ext'] += ok; hol[0] += not ok
        return f"**[?{w}]**" if q else f"{'**' + m[2] + w + '**'}"
    r = re.sub(r'(\[\?)?([A-Za-zäöüß]*)\{([\d ]+)\}(\])?', lambda m: rep(m), g)
    n = len(re.sub(r'\*', '', r).split()); h = hol[0] + len(re.findall(r'(?<!\*)\[\?[a-zäöü]', r))
    T['s'] += 1; T['c'] += h <= max(1, n // 10); T['t'] += h * 10 <= n
    T['rows'].append((sid, r[0].upper() + r[1:] if r[0].isalpha() else r, e, n, h))
bad = []                                     # sentences run over from one strip to the next: whole minutes are compared
for g in ('b01 b02', 'b17 b18', 'b20 b21 b22', 'b23 b24', 'b44 b45 b46') + tuple({x[:3] for x in list(used) + list(have)} - set('b01 b02 b17 b18 b20 b21 b22 b23 b24 b44 b45 b46'.split())):
    a = collections.Counter(n for b in g.split() for n in have[b]); c = collections.Counter(n for b in g.split() for n in used[b])
    if a != c: bad.append((g, dict(a - c), dict(c - a)))
print('numbers copied', sum(map(len, have.values())), 'used', sum(map(len, used.values())), 'mismatch', bad)
uc = collections.Counter(n for v in used.values() for n in v)
print('distinct', len(uc), 'in key', sum(v for k, v in uc.items() if k in pub and k not in add), 'added', sum(v for k, v in uc.items() if k in add), 'open', {k: v for k, v in uc.items() if k not in pub and k not in add})
print('places of the additions', {k: uc[k] for k in add})
L = ['# Sentences with numbers, drafts from Prague, October-November 1723 (second pass)', '',
 'Words written in numbers are in **bold**. `[x]` = value added here (`key-additions-2.tsv`, grade D, no test) or part of a word that rests on one; `[462]` = number without value; `[?x]` = doubtful. The rest was written in clear and follows the two copies, with abbreviations and punctuation lightly regularised. The excerpts begin and end with the copied strips, so many are cut; the English marks with [...] or [word] what the cut leaves out. The unedited output of the key is `decryption/minutes-2.txt`.', '',
 '<!-- measure: cipher_markup=** -->', '']
for k, T in tot.items():
    L += [f"## {k}. {T['date']} (images {T['im']})", '']
    L += [x for r in T['rows'] for x in (r[1].rstrip('.-') + '.', '')]
pathlib.Path('reading/drafts_de.md').write_text('\n'.join(L), encoding='utf-8')
L = ['# English translation of reading/drafts_de.md', '', '**Bold** = written in numbers; `[x]` in bold = value added here, grade D; `[462]` = number without value; [...] and [word] outside bold = cut or supplied for the sense.', '']
for k, T in tot.items():
    L += [f"## {k}. {T['date']} (images {T['im']})", '']; L += [x for r in T['rows'] for x in (f'{r[2][0].upper() + r[2][1:]}.', '')]
pathlib.Path('reading/drafts_en.md').write_text('\n'.join(L), encoding='utf-8')
c = ['minute\timages\tcipher words\tkey alone\tshare\twith added values\tshare\tsentences\tat most 1 hole or 1 in 10\tshare\tstrictly 1 in 10']
S = [0]*6
for k, T in tot.items():
    v = [T['w'], T['strict'], T['ext'], T['s'], T['c'], T['t']]; S = [x + y for x, y in zip(S, v)]
    c.append(f"{k} {T['date']}\t{T['im']}\t{v[0]}\t{v[1]}\t{v[1]/v[0]:.3f}\t{v[2]}\t{v[2]/v[0]:.3f}\t{v[3]}\t{v[4]}\t{v[4]/v[3]:.2f}\t{v[5]}")
c.append(f"all\t\t{S[0]}\t{S[1]}\t{S[1]/S[0]:.3f}\t{S[2]}\t{S[2]/S[0]:.3f}\t{S[3]}\t{S[4]}\t{S[4]/S[3]:.2f}\t{S[5]}")
(P/'COUNT-2.tsv').write_text('\n'.join(c) + '\n', encoding='utf-8'); print('\n'.join(c))
for T in tot.values():
    for r in T['rows']:
        if r[4] > max(1, r[3]//10): print('not clean', r[0], r[3], r[4])

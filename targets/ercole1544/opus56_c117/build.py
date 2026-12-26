#!/usr/bin/env python3
"""Rebuild and check the package. Fails if the reading departs anywhere from the key's output without being marked.
Usage: python3 -I build.py   (run in this folder; standard library only)"""
import re, unicodedata, difflib, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H/n).read_text(encoding='utf-8')
K = {}
for l in rd('base_key.tsv').splitlines():
    if l and l[0] != '#':
        p = l.split('\t'); K[p[0]] = p[1].strip().lstrip('?')
OVER = {'55':'ben','69':'cosi','28':'null','44':'sua maesta','L^o':'imperatore','CH':'che'}   # sources: key_values.tsv
K.update(OVER)
OPEN = {'63'}                      # values left open: shown as the bare number
def load(name):
    o = []
    for l in rd(name).splitlines():
        if l.strip() and l[0] != '#':
            p = l.split(); t = []
            for w in p[1:]:
                t += [w] if (w.isdigit() or w.startswith('L^') or w == 'CH') else list(w)
            o.append((p[0], t))
    return o
def val(s):
    v = '' if s in OPEN else K.get(s, '')
    if s == 'L': v = 'et'
    return '' if v == 'null' else (v.replace(' ', '') or f'<{s}>')
mine, pub = load('transcription_0117_0118.txt'), load('base_transcription.txt')
A = [(ln, s) for ln, t in mine for s in t]; B = [s for _, t in pub for s in t]
sm = difflib.SequenceMatcher(None, [s for _, s in A], B, False)
same = [None]*len(A)
for b in sm.get_matching_blocks():
    for i in range(b.size): same[b.a+i] = b.b+i
stream, own = '', []
for i, (_, s) in enumerate(A):
    v = val(s); stream += v; own += [i]*len(v)
def norm(w):
    w = unicodedata.normalize('NFD', w.lower().replace('v', 'u').replace('j', 'i'))
    return ''.join(c for c in w if c.isalpha() and not unicodedata.combining(c))
stream = stream.replace('v', 'u')
pos = 0; blocks = []; edits = []; words = []
for para in rd('reading_source.txt').splitlines():
    if not para.strip() or para[0] == '#': continue
    out = []; b0 = pos
    for tok in para.split():
        m = re.match(r'^([^A-Za-z<]*)(.+?)>(\[.*?\]|[^>]+?)([.,;:»]*)$', tok) if '>' in tok.replace('<?>','').replace('<', '', 0) else None
        if m and not (m[3] == ''):
            pre, raw, shown, post = m[1], m[2], m[3], m[4]
            r = raw if '<' in raw else norm(raw)
            r = r.lower()
            hole = shown[0] == '['
            kind = ('unread' if shown[1] in '.' or shown[1].isdigit() else 'proposed') if hole else 'repaired'
            txt = pre + shown.replace('_', ' ') + ('' if hole else '°') + post
        else:
            r, kind, txt, raw, shown = norm(tok), 'verbatim', tok.replace('_', ' '), '', ''
        got = stream[pos:pos+len(r)]
        if got != r: sys.exit(f'MISMATCH at {A[own[pos]][0]}: key gives {stream[pos:pos+25]!r}, reading has {tok!r}')
        ix = range(own[pos], own[pos+len(r)-1]+1)
        # apostrophes separate words in the count
        n = 1 + (len(re.findall(r"\w'\w", tok)) if kind == 'verbatim' else 0)
        j = [same[i] for i in ix]
        # "sure": published transcription has the same signs, side by side; nulls inside the word may differ
        jj = [same[i] for i in ix if val(A[i][1])]
        nul = {i for i,s in enumerate(B) if K.get(s) == 'null'}
        ok = None not in jj and all(set(range(a+1,b)) <= nul for a, b in zip(jj, jj[1:]))
        words.append((kind, n, ok))
        if kind != 'verbatim': edits.append((A[ix[0]][0], raw, shown, kind))
        out.append(txt); pos += len(r)
    blocks.append((A[own[b0]][0], A[own[pos-1]][0], ' '.join(out)))
if pos != len(stream): sys.exit(f'reading stops at {A[own[pos]][0]}: {stream[pos:pos+30]!r}')
c = lambda k, strict=False: sum(n for q, n, ok in words if q == k and (ok or not strict))
tot = sum(n for _, n, _ in words)
agree = sum(x is not None for x in same)
stats = [('word units', tot), ('verbatim from my signs', c('verbatim')), ('  of which both transcriptions agree ("sure")', c('verbatim', True)),
         ('repaired (°)', c('repaired')), ('proposed [?..]', c('proposed')), ('unread or open code', c('unread')),
         ('signs, this transcription', len(A)), ('signs, published transcription', len(B)), ('signs in agreement', agree)]
dec = []
for ln, t in mine:
    s = ''
    for x in t:
        v = '' if x in OPEN else K.get(x, '')
        if x == 'L': v = 'et'
        s += '.' if v == 'null' else f'[{x}]' if not v else f'[{v.upper()}]' if x == 'L' or x == 'CH' or x[:2] == 'L^' or (x.isdigit() and len(v) > 2) or x in ('31',) else v
    dec.append(f'{ln} {s}')
(H/'decryption_0117_0118.txt').write_text('# Unedited output of the key on transcription_0117_0118.txt, made by build.py. Nulls as ".", code words in [CAPITALS], codes without an accepted value as [number].\n'+'\n'.join(dec)+'\n', encoding='utf-8')
(H/'reading_0117_0118.md').write_text('''# Catalogue 1554, letter 5 (cc. 117r-118r): Italian reading

An unmarked word is exactly what the key gives for the signs. `word°` is an editorial repair, listed in [`editorial_0117_0118.md`](editorial_0117_0118.md). `[?word]` is a proposal from context or from the Vatican register, not a reading. `[46]` is a code with no accepted value. Everything in brackets counts as a hole. Word division, punctuation, capitals, accents, apostrophes and quotation marks are mine; u is kept for v as in the signs. Labels: E = c. 117r, F = c. 117v, G = c. 118r. Made by `build.py` from `reading_source.txt`; do not edit by hand.

'''+'\n\n'.join(f'IT[{a}-{b}]: {t}' for a, b, t in blocks)+'\n', encoding='utf-8')
(H/'editorial_0117_0118.md').write_text('# Every place where the reading departs from the key\'s output\n\nMade by `build.py`. "Key gives" is the raw output; numbers in angle brackets are codes without an accepted value.\n\n| Line | Key gives | Reading has | Kind |\n|---|---|---|---|\n'+'\n'.join(f'| {l} | `{r}` | {s.strip("[]") if k=="repaired" else "`"+s+"`"} | {k} |' for l, r, s, k in edits)+'\n', encoding='utf-8')
print("OK: every unmarked word equals the key output, no sign left out")
for k, v in stats: print(f'{k}: {v}'+(f' ({v/tot:.1%})' if k != 'word units' and 'signs' not in k else ''))
print(f'sign agreement: {agree/max(len(A),len(B)):.1%}')

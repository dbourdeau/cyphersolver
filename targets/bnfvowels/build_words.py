"""One-off: words.tsv from the sweep's reading tables (research/comma_pilot_2026-12-28/readings/). Splits phrases into words and records, for each
word, the letters that stand for themselves (self) and the reading with [ ] around letters that the scribe left out, abbreviated or lost."""
import pathlib, unicodedata, re
H = pathlib.Path(__file__).resolve().parent; R = H.parents[1]/'research/comma_pilot_2026-12-28/readings'
K = dict(zip('bfkpx', 'aeiou')); INF = 99
letters = lambda s: [c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha()]

def align(c, p):
    """cheapest way to lay the cipher letters c on the plain word p: a letter by the key 0, as itself 1 (0 if not b f k p x), plain letter not written 3, slip 5"""
    n, m = len(c), len(p); D = {(n, m): (0, '', ())}
    for i in range(n, -1, -1):
        for j in range(m, -1, -1):
            if (i, j) == (n, m): continue
            o = []
            if j < m: a = D[i, j+1]; o.append((a[0]+3, '['+p[j]+']'+a[1], a[2]))
            if i < n and j < m:
                a = D[i+1, j+1]
                if K.get(c[i]) == p[j]: o.append((a[0], p[j]+a[1], a[2]))
                if c[i] == p[j]: o.append((a[0]+(c[i] in K), p[j]+a[1], ((i,) if c[i] in K else ())+a[2]))
                o.append((a[0]+5, '{'+p[j]+'}'+a[1], a[2]))
            if i < n: a = D[i+1, j]; o.append((a[0]+6, '{}'+a[1], a[2]))
            D[i, j] = min(o)
    a = D[0, 0]; return a[0], a[1].replace('][', ''), a[2]

out = []
FIX = {'cfntxxm': '', 'lfgks': '', 'pppp': 'prepo'}      # words 1-2 of note 6 give letters but no sense
def add(ms, place, line, cipher, plain, note):
    place = {'f.17r': 'f. 17r', 'p.154': 'p. 154', 'last leaf, verso (view 186)': 'last leaf, verso', 'view 186': 'last leaf, verso', 'view 37': 'view 37, left'}.get(place, place)
    if cipher == '-': return
    if FIX.get(cipher) == '': plain = '?'
    if plain in ('', '?') or '?' in plain or '?' in cipher: out.append([ms, place, line, cipher, '', '?', '', note]); return
    c = letters(cipher); cost, read, s = align(c, letters(plain))
    if cipher == 'pppp': read, s = 'p[re]po', (0, 2)
    out.append([ms, place, line, cipher, ''.join(c), read, ','.join(map(str, s)), note])

rows = lambda f: [l.rstrip('\n').split('\t') for l in (R/f).read_text(encoding='utf8').splitlines() if l.strip() and l[0] != '#']
for r in rows('latin7299A.tsv'): add('latin7299A', 'f. '+r[0], r[1], r[2], r[3], r[4] if len(r) > 4 else '')
for r in rows('latin13090.tsv'): add('latin13090', 'f. '+r[0], r[1], r[2], r[3], r[4] if len(r) > 4 else '')
for n, r in enumerate(rows('latin7497.tsv'), 1):
    c = re.sub(r'\[[^\]]*\]', lambda m: '' if '.' in m[0] else '['+m[0][1:-1].replace(' ', '] [')+']', r[1]).replace('/', ' ').replace(' . ', ' ').split()
    p = re.sub(r'\[[.]*\]|\.\.', '', r[2]).replace('/', ' ').replace(' . ', ' ').replace('. ad', 'ad').split()
    note = r[3] if len(r) > 3 else ''
    if len(c) != len(p): print('count', n, c, p); continue
    for x, y in zip(c, p): add('latin7497', r[0], str(n), re.sub(r'\[[^\]]*\]', '', x) or '-', re.sub(r'[\[\]-]', '', y), note)
for r in rows('other.tsv'):
    ms = 'latin'+re.match(r'Latin (\d+)', r[0])[1]; pl = r[0].split(' ', 2)[2] if ms == 'latin17868' or ms == 'latin12711' else r[1]
    add(ms, pl, r[1] if pl != r[1] else '1', r[2], r[3], r[4] if len(r) > 4 else '')
(H/'words.tsv').write_text('# Cipher words read on the BnF images, 28 Dec 2026. letters = the cipher letters without marks; reading: [ ] = letters not written by the scribe (abbreviation, slip or\n# damage), { } = a letter written wrongly; self = positions (from 0) of b f k p x that stand for themselves. In Latin 7497 "line" is the number of the note.\n# ms\tplace\tline\tcipher\tletters\treading\tself\tnote\n' + ''.join('\t'.join(o)+'\n' for o in out), encoding='utf8', newline='\n')
print(len(out)); 0 and [print(o[0], o[1], o[2], o[3], o[5]) for o in out if '{' in o[5] or '?' in o[5]]

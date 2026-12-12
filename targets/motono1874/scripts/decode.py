"""motono1874: decipher the figure groups of Telegram No. 170 with the 1874 grid and count the reading.
The sender wrote most groups ROW digit first (the reverse of the grid's own rule); eight groups in rows 3-4 read only
column digit first (the grid's rule, and the clerk's red kana). 5500 = cell 55 + 00 = voiced シ (ジ).
The final group 97110000 = 97 (ド, row first) followed by the figure 110000.
usage: python -I scripts/decode.py   (from the target folder; writes reading/DECRYPTION.txt, prints the counts)"""
import pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent.parent
grid = {}
for l in (HERE / 'key' / 'grid_1874.tsv').read_text(encoding='utf-8').splitlines():
    if l[:1].isdigit():
        n, sign, reading = l.split('\t'); grid[n] = (sign, reading)
COLUMN_FIRST = {(3, 8), (3, 9), (3, 10), (4, 6), (4, 7), (4, 8), (4, 9), (4, 10)}
rows = collections.defaultdict(list)
for l in (HERE / 'transcription' / 'settled.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip(): continue
    f = l.split('\t'); rows[int(f[0])].append(f[1])
def value(g, row_first):
    base = g[:2]; key = base[::-1] if row_first else base
    r = grid[key][1]
    if g.endswith('00') and len(g) == 4: r += '゛'
    return r
out = ['# motono1874: decipherment of the figures (Waseda University Library, Okuma Papers i14_a4582).',
       '# Per line: the groups; the value read row digit first (r) and column digit first (c, = the clerk\'s red kana);',
       '# the value used (c for the eight groups in COLUMN_FIRST, otherwise r).', '']
stream = []
for ln in sorted(rows):
    gs = rows[ln]; used = []
    out.append('line %d: %s' % (ln, ' '.join(gs)))
    rv, cv = [], []
    for i, g in enumerate(gs, 1):
        if g == '97110000':
            rv.append(value('97', True)); cv.append(value('97', False)); used.append(value('97', True) + ' 110000'); continue
        rv.append(value(g, True)); cv.append(value(g, False))
        used.append(cv[-1] if (ln, i) in COLUMN_FIRST else rv[-1])
    out.append('  r: ' + ' '.join(rv)); out.append('  c: ' + ' '.join(cv)); out.append('  used: ' + ' '.join(used))
    stream += used
text = ''.join(x.replace(' ', '') for x in stream).replace('゛', '゙')
import unicodedata
text = unicodedata.normalize('NFC', text)
out += ['', 'continuous: ' + text, '(clear, after the figures) above is not in England.']
(HERE / 'reading' / 'DECRYPTION.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('groups:', sum(len(v) for v in rows.values()), '| read column first:', len(COLUMN_FIRST))
print(text)
tab = [l.split('\t') for l in (HERE / 'reading' / 'READING_table.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip()]
c = collections.Counter(t[3] for t in tab)
print('words:', len(tab), dict(c), '| certain share %.3f | certain+probable %.3f' % (c['certain'] / len(tab), (c['certain'] + c['probable']) / len(tab)))
joined = ''.join(t[1] for t in tab)
print('table kana match the decryption:', joined == text.replace('110000', ''))

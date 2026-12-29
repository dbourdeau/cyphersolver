"""Apply key.tsv to transcription.txt, nothing corrected; write decryption.txt and validation.tsv; check and count the reading.
    python decode.py [--check]     --check writes nothing; exit 1 if decryption.txt or an unmarked place of reading.md differs
One label is one sign. {..} = nulls. The label F stands for two signs of the sheet, i and l; the contributor tells them apart
on the image by shape, and F_L lists the places (row, sign) of the l. All other F are i."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
F_L = {(1, 38), (2, 33), (4, 18), (5, 1), (8, 32), (10, 22), (10, 29), (11, 6)}
F_I = {(4, 22), (8, 4), (12, 4), (13, 7), (15, 1)}
rd = lambda f: (H / f).read_text(encoding='utf-8').splitlines()
KEY = {p[0]: p[1] for p in (l.split('\t') for l in rd('key.tsv')[1:])}
SIGNWORDS = {'che', 'non', 'per', 'come', 'Janua', 'Rex Ferdinandus', 'la M.ta del Re', 'la M.ta soa', 'la S. v.'}
norm = lambda s: re.sub(r'[^a-z#]', '', s.lower().replace('v', 'u').replace('j', 'i'))
out, pairs, n, sheet = [], [], 0, 0
for l in rd('transcription.txt'):
    m = re.match(r'L(\d\d): (.*)', l)
    if not m: continue
    r, line = int(m[1]), ''
    for i, s in enumerate(re.sub(r'\{.*?\}', '', m[2]).split(), 1):
        if s == 'F':
            assert (r, i) in F_L | F_I, (r, i)
            s = 'F(l)' if (r, i) in F_L else 'F(i)'
        v = KEY.get(s); n += 1; sheet += v is not None and s != 'T^i'
        line += '<%s>' % s if v is None else '[%s]' % v if v in SIGNWORDS else v
        pairs.append((s, norm(v) if v else '?'))
    out.append('%02d %s' % (r, line))
text = '# transcription.txt with key.tsv, by decode.py, nothing corrected; nulls left out; [..] = one sign for the word; <..> = no value\n' + '\n'.join(out) + '\n'
bold = ' '.join(re.findall(r'\*\*(.+?)\*\*', (H / 'reading.md').read_text(encoding='utf-8').split('## Text')[1], re.S))
got = norm(re.sub(r'\[[^<\]]*<([^\]]*)\]', lambda m: m[1].replace('?', '#'), bold))
key = ''.join('#' if v == '?' else v for _, v in pairs)
ones = bold
for p in ('la S.V.', 'la M.ta del Re', 'la M.ta soa', 'Rex Ferdinandus'): ones = ones.replace(p, p.replace(' ', '_'))
words = [w for w in ones.replace("'", ' ').split() if re.search(r'\w', w)]; holes = [w for w in words if '[' in w]
print(n, 'signs without the nulls;', sheet, 'with a value on the sheet,', sum(s == 'T^i' for s, _ in pairs), 'T^i,', key.count('#'), 'undecided')
print('reading', 'follows the key' if got == key else 'HAS UNMARKED CHANGES'); print(len(words), 'cipher words,', len(holes), 'with a mark:', ' | '.join(holes))
if '--check' in sys.argv: sys.exit(got != key or (H / 'decryption.txt').read_text(encoding='utf-8') != text)
(H / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
(H / 'validation.tsv').write_text('# model: it-cinquecento\n# source: transcription.txt with key.tsv (decode.py); nulls left out\n' + ''.join('%s\t%s\n' % p for p in pairs), encoding='utf-8', newline='\n')

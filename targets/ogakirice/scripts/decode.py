"""ogakirice: decipher the katakana of i14_a4670 with the Army's 1877 kana table no. 1 and count the reading.
usage: python -I scripts/decode.py   (from the target folder; writes reading/DECRYPTION.txt, prints the counts)"""
import pathlib, unicodedata, collections
HERE = pathlib.Path(__file__).resolve().parent.parent
tab = {}
for l in (HERE / 'key' / 'army1877_table1.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#'):
        c, p = l.split('\t'); tab[c] = p
def dec(sign):
    d = unicodedata.normalize('NFD', sign.replace('゛', '゙'))
    base, marks = d[0], d[1:]
    return unicodedata.normalize('NFC', tab.get(base, base) + marks)
out = ['# ogakirice: decipherment with Army table no. 1 of 1877 (key/army1877_table1.tsv); ン and voicing carried over.', '']
stream = ''
for l in (HERE / 'transcription' / 'settled.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('C'):
        col, signs = l.split('\t'); signs = signs.split()
        p = ''.join(dec(s) for s in signs); stream += p
        out += ['%s cipher: %s' % (col, ''.join(signs)), '%s plain:  %s' % (col, p)]
out += ['', 'continuous: ' + stream]
(HERE / 'reading' / 'DECRYPTION.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(stream)
rows = [l.split('\t') for l in (HERE / 'reading' / 'READING_table.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip()]
c = collections.Counter(r[3] for r in rows)
print('words:', len(rows), dict(c), '| certain share %.3f | certain+probable %.3f' % (c['certain'] / len(rows), (c['certain'] + c['probable']) / len(rows)))
print('table kana match the decryption:', ''.join(r[1] for r in rows) == stream)

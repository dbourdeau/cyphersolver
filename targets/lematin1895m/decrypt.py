"""Le Matin, Petite correspondance, the M. M. / M. notices of 13 and 19 January 1895: mixed substitution.
The key (key.tsv, cipher -> plain) was rebuilt here from the cipher groups; plain u has two cipher letters (x, z).
Cipher letters with no value in the key (q, u) come out as '?'.
Run: python decrypt.py  (reads cipher_words.txt and key.tsv; writes decryption.txt and validation.tsv)."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip())


def dec(w):
    return ''.join(KEY.get(c.lower(), '?') for c in w if c.isascii() and c.isalpha())


rows, val = ['# date\tcipher group\tplain (key.tsv)'], []
for line in (HERE / 'cipher_words.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip() or line.startswith('#'):
        continue
    date, groups = line.split('\t')
    for g in groups.split():
        rows.append(f'{date}\t{g}\t{dec(g)}')
        val += [f'{c}\t{p}' for c, p in zip((c.lower() for c in g if c.isalpha()), dec(g)) if p != '?']
(HERE / 'decryption.txt').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
(HERE / 'validation.tsv').write_text('# model: fr-modern\n# source: decrypt.py on cipher_words.txt (transcription.txt)\n' + '\n'.join(val) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(rows))
print(len(rows) - 1, 'groups,', len(val), 'letters with a key value')

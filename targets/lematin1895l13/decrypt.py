"""Le Matin, Petite correspondance, the L. 13 notices of 13 December 1895 and 13 January 1896: Atbash.
Each letter is replaced by its mirror in the alphabet (a <-> z, b <-> y, ..., m <-> n), so the same table enciphers and deciphers.
Run: python decrypt.py  (reads cipher_words.txt; writes decryption.txt and validation.tsv)."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent


def dec(w):
    return ''.join(chr(219 - ord(c.lower())) for c in w if c.isascii() and c.isalpha())


rows, val = ['# date\tcipher group\tAtbash'], []
for line in (HERE / 'cipher_words.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip() or line.startswith('#'):
        continue
    date, groups = line.split('\t')
    for g in groups.split():
        rows.append(f'{date}\t{g}\t{dec(g)}')
        val += [f'{c}\t{p}' for c, p in zip((c.lower() for c in g if c.isalpha()), dec(g))]
(HERE / 'decryption.txt').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
(HERE / 'validation.tsv').write_text('# model: fr-modern\n# source: decrypt.py on cipher_words.txt (transcription.txt)\n' + '\n'.join(val) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(rows))
print(len(rows) - 1, 'groups,', len(val), 'letters')

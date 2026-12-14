"""Le Matin, Petite correspondance, the JULES notices of 21 and 23 May 1897: Caesar shift of one.
Each plain letter is written as the next letter of the alphabet (a -> b, ..., z -> a); deciphering steps back one.
Run: python decrypt.py  (reads cipher_words.txt; writes decryption.txt and validation.tsv)."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent


def dec(w):
    return ''.join(chr((ord(c.lower()) - 98) % 26 + 97) for c in w if c.isascii() and c.isalpha())


rows, val = ['# date\tcipher group\tshift -1'], []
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

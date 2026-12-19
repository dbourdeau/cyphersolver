"""Le Matin, Petite correspondance, the B. B. notices of 1 Feb - 19 Aug 1895: Caesar shift.
Each plaintext letter is written 15 places on (a->p, e->t, j->y, ...), so deciphering moves each cipher letter 15 back.
Run: python decrypt.py  (reads cipher_words.txt; writes decryption.txt and validation.tsv)."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
SHIFT = 15


def dec(w):
    return ''.join(chr((ord(c.lower()) - 97 - SHIFT) % 26 + 97) for c in w if c.isascii() and c.isalpha())


rows, val = ['# date\tcipher group\tshift -15 (key: plain a = cipher p)'], []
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

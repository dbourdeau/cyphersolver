"""Swap the letter pairs of key.tsv in every printed word (u = v); writes decryption.txt. The clear part of a mixed word is swapped too."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
out = []
for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    note, word = l.split('\t')[:2]
    w = word.lower().replace('u', 'v')
    out.append(f"{note}\t{word}\t{''.join(K.get(c, c) for c in w if c.isalpha())}")
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(out))

"""Apply key.tsv to words.tsv; writes decryption.txt. Figures 1-9 and 55; ":n" = n bars or n dots; other letters are plain."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
out = []
for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    place, signs, reading, state, _ = l.split('\t')
    out.append(place + '\t' + (signs if state == 'open' else ''.join(K.get(s, s) for s in signs.split())))
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(out))

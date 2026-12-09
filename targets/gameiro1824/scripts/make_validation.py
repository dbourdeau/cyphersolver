"""Write ../validation.tsv for docs/_validate.py: every cipher group of the four letters in text order with the letter
the reading gives it ('-' = padding null or the nasal mark after -ao, '?' = unread). Run from this folder."""
import pathlib, settled, reading
HERE = pathlib.Path(__file__).resolve().parent
toks = lambda s: [t for t in s.split() if t not in (',', ';')]
out = ['# model: pt-modern', '# source: scripts/settled.py (groups) and scripts/reading.py (readings); 4298, 4316, 4296, 4297 in that order',
       '# note: ç written with the s signs, ã as a; nulls and the nasal mark (dx, 11) as -']
for let in ('4298', '4316', '4296', '4297'):
    for L, s in settled.CIPHER[let]:
        for sg, ch in zip(toks(s), reading.R[let][L]):
            out.append(f'{sg}\t' + {'0': '-', '~': '-'}.get(ch, ch))
(HERE.parent / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(len(out) - 3, 'tokens')

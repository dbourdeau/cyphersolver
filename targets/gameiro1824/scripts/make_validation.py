"""Write ../validation.tsv for docs/_validate.py and docs/_reading_verdict.py: every cipher group of the four letters
in text order with what the reading gives it. '-' = a null or the nasal mark after -ao (adds no letter); '?' = unread.
Where the reading departs from the sign's value in ../key/key_v1.tsv (the sign's commonest reading), the reading is
marked in brackets: '[-]' = a letter sign read as padding (4298 start and end), '[m]' = hr under the m of
'recebemos' (4298 L02), '[a]' = the curl-ended bar for the a of 'Constituicao' (4298 L10). Run from this folder."""
import collections, pathlib, settled, reading
HERE = pathlib.Path(__file__).resolve().parent
toks = lambda s: [t for t in s.split() if t not in (',', ';')]
seq = [(sg, ch) for let in ('4298', '4316', '4296', '4297') for L, s in settled.CIPHER[let]
       for sg, ch in zip(toks(s), reading.R[let][L])]
common = {}
for sg in {sg for sg, _ in seq}:
    common[sg] = collections.Counter(ch for t, ch in seq if t == sg).most_common(1)[0][0]   # as key_v1.py
out = ['# model: pt-modern', '# source: scripts/settled.py (groups) and scripts/reading.py (readings); 4298, 4316, 4296, 4297 in that order',
       '# note: ç written with the s signs, ã as a; nulls and the nasal mark (dx, 11) as -; departures from key/key_v1.tsv in [ ]']
for sg, ch in seq:
    v = {'0': '-', '~': '-'}.get(ch, ch)
    out.append(f'{sg}\t' + (v if ch == common[sg] else f'[{v}]'))
(HERE.parent / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(len(out) - 3, 'tokens;', sum('[' in l for l in out[3:]), 'marked departures')

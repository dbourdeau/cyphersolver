"""validation.tsv for docs/_validate.py: the corrected transcription of 0140-0143 with the key and gloss values."""
import os
import replay

HERE = os.path.dirname(os.path.abspath(__file__))
k = replay.load_key()
out = ['# model: la-letters',
       '# source: transcription_1723.txt decoded with verification/key_v1.tsv and key_1723_gloss.tsv (images 0140-0143)',
       '# note: 498 codes; 166, 170 and 461 left unread (no confirmed value); nulls read as -']
for label, codes in replay.runs():
    for c in codes:
        v = k.get(c)
        out.append(f"{c}\t" + ('?' if c in replay.OPEN or v is None else (v.replace(' ', '') or '-')))
open(os.path.join(HERE, 'validation.tsv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')

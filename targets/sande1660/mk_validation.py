"""Writes validation.tsv (sign TAB value, in text order) for docs/_validate.py, from key.txt, full/transcription_full.txt and
full/word_table.tsv. Signs of words that are not counted as read get '?'; an empty sign gets '-'. Standard library only."""
import csv, os
from replay import H, key
K = key()
with open(os.path.join(H, 'validation.tsv'), 'w', encoding='utf-8') as f:
    f.write('# source: full/word_table.tsv with key.txt (mk_validation.py)\n'
            '# note: signs of the 119 words not counted as read are ?; code groups carry their word; empty signs are -\n')
    for r in list(csv.reader(open(os.path.join(H, 'full', 'word_table.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]:
        for t in r[2].split('.'):
            u = t.rstrip('\'"~')
            f.write('%s\t%s\n' % (u, '?' if r[3] != '-' else (K[u] or '-')))

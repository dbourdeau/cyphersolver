"""Write validation.tsv (pairs for docs/_validate.py): every legible cipher group of transcription.txt with the letter
David Oranchak's key gives it. Group 186 (no value) is written '?' (unread). Partly lost groups and holes are left out.
Writes only validation.tsv in this folder.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import replay

rows = ['# model: fr-1750-nospace',
        '# source: transcription.txt with contributor_oranchak/key.txt (replay.py mechanical())',
        '# note: one cipher group per line; clear text, partly lost groups and holes left out; 186 has no value']
for label, words in replay.mechanical():
    for w in words:
        for unit, val in w:
            if unit is None or not unit.isdigit():
                continue
            rows.append('%s\t%s' % (unit, val if val else '?'))
open(os.path.join(HERE, 'validation.tsv'), 'w', encoding='utf8', newline='\n').write('\n'.join(rows) + '\n')
print(len(rows) - 3, 'pairs')

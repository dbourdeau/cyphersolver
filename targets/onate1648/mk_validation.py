"""Write validation.tsv for docs/_validate.py: each cipher token of the nine cipher lines with the value
contributor_vandergalien/key.json gives it (nulls '-'). The reading has no holes, so every token is read."""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'contributor_vandergalien')
key = {s['code']: s.get('value') for s in json.load(open(os.path.join(D, 'key.json'), encoding='utf8'))['signs']}
out = ['# model: es-golden-age', '# source: contributor_vandergalien/transcription.txt (lines 4136.1-9) and key.json',
       '# note: the key output, unedited; empty key values are nulls']
for line in open(os.path.join(D, 'transcription.txt'), encoding='utf8'):
    if not line.startswith('4136.'):
        continue
    rest = re.sub(r'\{[^}]*\}', ' ', line.split(' ', 1)[1])
    for t in rest.split():
        v = key.get(t)
        out.append('%s\t%s' % (t, '-' if v == '' else (v if v else '?')))
open(os.path.join(HERE, 'validation.tsv'), 'w', encoding='utf8').write('\n'.join(out) + '\n')
print(len(out) - 3, 'tokens')

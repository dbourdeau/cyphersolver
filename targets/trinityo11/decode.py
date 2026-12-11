"""Project-side check: apply key.tsv to transcription.tsv.  python targets/trinityo11/decode.py
Writes nothing; prints each line's decode and the number of signs. U and V share one sign (printed U)."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
key = {r['sign']: r['value'][0] for r in csv.DictReader(open(os.path.join(HERE, 'key.tsv'), encoding='utf8'), delimiter='\t')}
n = 0
for l in open(os.path.join(HERE, 'transcription.tsv'), encoding='utf8'):
    if l.startswith('#') or not l.strip():
        continue
    lid, folio, signs = l.rstrip('\n').split('\t')
    words = [w.split() for w in signs.split(' / ')]
    n += sum(map(len, words))
    print(lid, folio, ' '.join(''.join(key[s.lstrip('^')] for s in w) for w in words), sep='\t')
print('signs', n)

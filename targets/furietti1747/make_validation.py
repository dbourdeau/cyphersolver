"""Write validation.tsv for docs/_validate.py: every cipher group of the three letters in text order with the value
key.tsv gives it (two-digit groups and code words; code words lower case without spaces); nulls and the key's
punctuation groups '-'; groups with no value '?'. Rules of verification/test/v2/decode.py.
usage: python -I make_validation.py > validation.tsv"""
import sys, re
sys.path.insert(0, 'verification/test/v2')
from decode import load_key, runs, parse
pairs, codes, punct = load_key('key.tsv')
print('# model: it-modern')
print('# source: transcription_R8374.txt, transcription_R8376.txt, transcription_R8380.txt with key.tsv (make_validation.py)')
print('# note: values as the key gives them, unchanged; code words with a value graded probable are included')
for f in ['transcription_R8374.txt', 'transcription_R8376.txt', 'transcription_R8380.txt']:
    for r in runs(f):
        if r.startswith('['): continue
        for k, g in parse(r):
            if k in ('N', 'P'): print(f'{g}\t-'); continue
            v = codes.get(g, (None,))[0] if k == 'C' else pairs.get(g, (None,))[0]
            print(f'{g}\t' + (re.sub(r"[^a-z]", "", v.lower()) if v else '?'))

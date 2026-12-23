"""python make_validation.py > validation.tsv: every cipher sign with the value key.tsv gives it, for docs/_validate.py."""
import replay
k = replay.key(); print('# model: fr-1600-letters\n# source: transcription.txt with key.tsv\n# note: values as the key gives them, nothing corrected; M1 = a throughout; nulls -')
for _, s in replay.lines():
    for x in s:
        v = k.get(x, '?'); print(x + '\t' + v.split('|')[0].replace(' ', ''))

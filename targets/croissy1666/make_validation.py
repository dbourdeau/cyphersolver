"""python make_validation.py > validation.tsv: every cipher sign with the value key.tsv gives it, for docs/_validate.py."""
import replay
k = replay.key(); print('# model: fr-1600-letters\n# source: transcription.txt with key.tsv\n# note: values as the key gives them, nothing corrected; nulls -')
for _, s in replay.lines():
    for x in s:
        print(x + '\t' + k.get(x, '?').split('|')[0].replace(' ', ''))

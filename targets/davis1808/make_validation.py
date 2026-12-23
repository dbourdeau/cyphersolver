"""python make_validation.py > validation.tsv: every number with the value key.tsv gives it (G and E; the rest ?), for docs/_validate.py."""
import replay
k = replay.key(); print('# model: en-modern\n# source: the four transcriptions with key.tsv\n# note: values as the key gives them, nothing corrected; numbers without a value from a decipherment ?')
for _, _, s in replay.lines():
    for w in s:
        for x in replay.split(w)[0]: print(x + '\t' + k.get(x, '?').replace(' ', ''))

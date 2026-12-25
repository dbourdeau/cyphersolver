"""python make_validation.py > validation.tsv: every cipher number with the value key.tsv gives it, for docs/_validate.py."""
import replay
print('# model: fr-1600-letters\n# source: the three transcriptions with key.tsv\n# note: values as the key gives them, nothing corrected; null -')
for _, _, t, v in replay.tokens():
    if v is not None: print(t + '\t' + ('-' if v == '' else v.replace(' ', '')))

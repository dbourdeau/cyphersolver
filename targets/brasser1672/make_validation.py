"""python make_validation.py > validation.tsv: every cipher letter with the value key.tsv gives it, for docs/_validate.py."""
import replay
k = replay.key(); print('# model: nl-modern\n# source: transcription_dewitt.txt with key.tsv\n# note: values as the key gives them, nothing corrected')
for w in replay.words():
    for s, _ in w: print(f'{s}\t{k[s]}')

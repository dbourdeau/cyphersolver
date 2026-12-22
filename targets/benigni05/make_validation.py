"""python make_validation.py > validation.tsv: every cipher figure with the value key.tsv gives it, for docs/_validate.py."""
import replay
k = replay.key(); print('# model: hu-modern\n# source: transcription_R4944.txt with key.tsv\n# note: values as the key gives them, nothing corrected')
for p in 'HG':
    for r in replay.runs(p):
        for s in r: print(f'{s}\t{k[s]}')

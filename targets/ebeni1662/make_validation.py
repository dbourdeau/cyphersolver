"""python make_validation.py > validation.tsv: every cipher sign with the value key.tsv gives it, for docs/_validate.py."""
import replay
k = replay.key(); print('# model: hu-modern\n# source: transcription_R4947/R4945/R4946.txt with key.tsv\n# note: values as the key gives them, nothing corrected')
for r in replay.RECS:
    for w in replay.words(r):
        for s, _ in w: print(f"{s}\t{'?' if s == '_' else k[s]}")

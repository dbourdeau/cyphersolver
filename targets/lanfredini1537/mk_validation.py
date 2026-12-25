"""python mk_validation.py > validation.tsv: every cipher sign with the value of key.tsv, for docs/_validate.py."""
import sys
import replay
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
print('# model: it-cinquecento\n# source: transcription.txt with key.tsv\n# note: values as the key gives them, slips not corrected; nulls -; the blot C.84 unread')
for _, t, v in replay._rows():
    print(t + '\t' + v)

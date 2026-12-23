"""Apply key.tsv to transcription.txt, unedited: python decode.py > decryption.txt"""
import os, sys
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
here = os.path.dirname(os.path.abspath(__file__))
key = dict(l.split('\t')[:2] for l in open(os.path.join(here, 'key.tsv'), encoding='utf-8') if not l.startswith('#'))
print('# Output of decode.py, unedited; word codes in square brackets.')
for l in open(os.path.join(here, 'transcription.txt'), encoding='utf-8'):
    if not l.startswith('#'):
        n, _, t = l.partition(':')
        print(n + ': ' + ' '.join(key.get(x, '?') for x in t.split()))

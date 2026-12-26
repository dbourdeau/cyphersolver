"""Apply key.tsv to transcription.txt and print the plain letters by passage; _ = word space written in the cipher. Run: python decode.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not l.startswith('#'):
        n, s = l.split(': '); print(n + ': ' + ''.join(K[x] for x in s.split()))

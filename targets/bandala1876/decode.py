"""Apply key.tsv to transcription.txt and print the plain letters by line. Run: python decode.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
K = dict(l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not l.startswith('#'): print(''.join(K.get(c, c) for c in l))

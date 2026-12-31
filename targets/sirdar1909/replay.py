"""Key replay: key.tsv over the cipher of transcription.txt, compared with the bold words of reading.md (docs/_replay.py).
The cipher runs on (no word division); v at both ends is a null. [ ] marks a letter the key does not give."""
import re, pathlib
from decode import KEY, cipher

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {'g': ['g']}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    units = [x for x in cipher().lower() if x.isalpha()]
    return [('A', [[(u, KEY.get(u)) for u in units]])]


def reading():
    t = (H / 'reading.md').read_text(encoding='utf-8')
    return {'A': ' '.join(re.findall(r'[*][*](.*?)[*][*]', t, re.S))}

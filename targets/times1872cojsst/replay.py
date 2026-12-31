"""Key replay for docs/_replay.py: key.tsv applied to transcription.txt, compared with reading.md."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    key = dict(l.split('\t')[:2] for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if '\t' in l and l[0] != '#')
    text = ' '.join(l for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#')
    words = [w for w in re.split(r'[\s\-]+', text) if w]
    # [x] = the key needs x, the print shows another letter: no value taken from it
    return [('1', [[(c, None if len(c) == 3 else key[c.lower()]) for c in re.findall(r'\[.\]|\w', w)] for w in words])]


def reading():
    t = (HERE / 'reading.md').read_text(encoding='utf-8')
    return {'1': ' '.join(l[1:] for l in t.splitlines() if l.startswith('>')).replace(' - ', ' ')}

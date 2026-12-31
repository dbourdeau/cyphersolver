"""Key replay for docs/_replay.py: key.tsv applied to transcription.txt."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    key = {}
    for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        f = l.split('\t')
        if len(f) > 2 and f[0] != 'sign':
            key[f[0]] = f[1].replace(' ', '')
    units = []
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if re.match(r'\d\d  ', l):
            units += [(t, key.get(t)) for t in re.sub(r'\{[^}]*\}|\[[^\]]*\]', ' ', l[4:]).split()]
    return [('r5451', [units])]


def reading():
    s = (HERE / 'reading.md').read_text(encoding='utf-8').split('## Reading')[1].split('## Note')[0]
    return {'r5451': ' '.join(re.sub(r'\{[^}]*\}', ' ', s).split())}

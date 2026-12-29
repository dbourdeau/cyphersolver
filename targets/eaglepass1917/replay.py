"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt (17 April 1917) and
beling_1919/transcription.txt (14 June 1919, N1175), first reading of every [a/b], against the
marked texts in reading.md and beling_1919/reading.md (between the <!-- replay --> comments).
Each cipher letter is a unit; the groups do not mark word division, so words are counted over
the words of the reading."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt and beling_1919/transcription.txt',
    'reading': 'reading.md and beling_1919/reading.md',
}
POLYPHONY = {}


def _key():
    k = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('cipher\t') or not line.strip():
            continue
        c, p = line.split('\t')[:2]
        k[c] = p
    return k


def _load_words(path, k):
    words = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        groups = re.sub(r'\[(\w)/\w\]', r'\1', line.rstrip('\n').split('\t')[1]).replace('/', '')
        for g in groups.split():
            words.append([(ch, k.get(ch)) for ch in g])
    return words


def _load_reading(path):
    s = open(path, encoding='utf-8').read()
    t = s.split('<!-- replay -->')[1].split('<!-- /replay -->')[0]
    return ' '.join(t.split())


def mechanical():
    k = _key()
    return [
        ('telegram', _load_words(os.path.join(HERE, 'transcription.txt'), k)),
        ('n1175', _load_words(os.path.join(HERE, 'beling_1919', 'transcription.txt'), k)),
    ]


def reading():
    return {
        'telegram': _load_reading(os.path.join(HERE, 'reading.md')),
        'n1175': _load_reading(os.path.join(HERE, 'beling_1919', 'reading.md')),
    }

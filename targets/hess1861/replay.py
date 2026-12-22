"""Hess's music through key.tsv, one word a bar, against reading_hess1861.txt (docs/_replay.py)."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'scripts'))
from decode import KEY, words  # noqa: E402

DIVIDED = True
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='music_hess1861.tsv', reading='reading_hess1861.txt')


def mechanical():
    return [('music', [[(s, KEY.get(s)) for s in signs] for _, signs in words()])]


def reading():
    return {'music': ' '.join(l for l in open(ROOT / 'reading_hess1861.txt', encoding='utf-8').read().split('\n') if l and l[0] != '#')}

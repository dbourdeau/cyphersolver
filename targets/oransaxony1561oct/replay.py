"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt (decode.py), word by word as alignment.tsv
divides the signs, compared with the words of reading.md. count_words.py checks that alignment.tsv holds exactly the
signs of transcription.txt and the words of reading.md, both in order."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def _rows():
    rows = [r.split('\t') for r in (HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines() if r and not r.startswith('#')]
    n = {}
    for r in rows[1:]:
        d = dict(zip(rows[0], r))
        n[d['line']] = n.get(d['line'], 0) + 1
        yield 'line %s word %d' % (d['line'], n[d['line']]), d


def mechanical():
    k = decode.key()
    return [(lab, [[(u, decode.value(u, k)) for u in decode.units(r['signs'].split(), k) if k[u].get('kind') != 'point']])
            for lab, r in _rows()]


def reading():
    return {lab: r['reading'] for lab, r in _rows()}

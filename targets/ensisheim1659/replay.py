"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with the cipher words of reading.md. alignment.tsv says
which signs belong to which word; count_words.py checks that its signs are those of transcription.txt and its words those of reading.md, both in order."""
import re
import unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def fold(s):
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower())).replace('v', 'u').replace('j', 'i')


def table(name):
    rows = [r.split('\t') for r in (HERE / name).read_text(encoding='utf-8').splitlines()]
    return [dict(zip(rows[0], r + [''] * (len(rows[0]) - len(r)))) for r in rows[1:]]


def key():
    return {r['sign']: r['value'] for r in table('key.tsv')}


def lines():
    """(line label, signs) with the clear words removed."""
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln[:1].isdigit():
            k, r = ln.split(' ', 1)
            yield k, re.sub(r'\{[^}]*\}', ' ', r).split()


def _rows():
    n = {}
    for r in table('alignment.tsv'):
        n[r['line']] = n.get(r['line'], 0) + 1
        yield 'f. %s word %d' % (r['line'], n[r['line']]), r


def mechanical():
    k = key()
    return [(lab, [[(s, '' if k.get(s) == '-' else k.get(s)) for s in r['signs'].split()]]) for lab, r in _rows()]


def reading():
    return {lab: r['reading'] for lab, r in _rows()}

"""Replay adapter for docs/_replay.py: key.tsv applied to transcription_dewitt.txt, compared with reading_dewitt.md."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription_dewitt.txt'], 'reading': ['reading_dewitt.md']}


def key():
    rows = (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]
    return dict(r.split('\t')[:2] for r in rows if r)


def words():
    """Cipher words: lists of (sign, doubtful). '=' at a line end joins two lines; rr is one sign (w)."""
    text = ''
    for ln in (HERE / 'transcription_dewitt.txt').read_text(encoding='utf-8').splitlines():
        if ln and not ln.startswith('#'):
            text += ln.split(' ', 1)[1].lower() + '\n'
    out = []
    for w in re.sub(r'=\s*', '', text).replace('~', '').split():
        out.append([(m[0], bool(m[1])) for m in re.findall(r'(rr|[a-z])(\??)', w)])
    return out


def mechanical():
    k = key()
    return [('dewitt', [[(s, k[s]) for s, _ in w] for w in words()])]


def reading():
    return {'dewitt': (HERE / 'reading_dewitt.md').read_text(encoding='utf-8').split('\n\n', 1)[1]}

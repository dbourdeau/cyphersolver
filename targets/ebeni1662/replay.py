"""Replay adapter for docs/_replay.py: key.tsv applied to the three transcriptions, compared with the three readings.
Text written in clear ({...}) is left out on both sides."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
RECS = ('R4947', 'R4945', 'R4946')
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription_%s.txt' % r for r in RECS],
           'reading': ['reading_%s.md' % r for r in RECS]}


def key():
    rows = (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]
    return dict(r.split('\t')[:2] for r in rows if r)


def words(rec):
    """Cipher words of one record: lists of (sign, doubtful); '_' = a lost sign. '=' at a line end joins two lines."""
    text = ''
    for ln in (HERE / f'transcription_{rec}.txt').read_text(encoding='utf-8').splitlines():
        if ln and not ln.startswith('#'):
            text += ln.split(' ', 1)[1] + '\n'
    text = re.sub(r'=\s*(\[x\]\s*)?', '', re.sub(r'\{[^}]*\}', ' ', text)).replace('[x]', ' ').replace('[_]', '_')
    out = []
    for w in text.split():
        u = [(m[0], bool(m[1])) for m in re.findall(r'([A-Za-z0-9_])(\??)', w)]
        if u:
            out.append(u)
    return out


def mechanical():
    k = key()
    return [(r, [[(s, None if s == '_' else k[s]) for s, _ in w] for w in words(r)]) for r in RECS]


def reading():
    out = {}
    for r in RECS:
        t = (HERE / f'reading_{r}.md').read_text(encoding='utf-8').split('\n\n', 1)[1]
        out[r] = re.sub(r'\((second page|outer side, a postscript)\)|\{[^}]*\}', ' ', t)
    return out

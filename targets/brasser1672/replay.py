"""Replay adapter for docs/_replay.py: key.tsv applied to each letter's transcription, compared with its reading.
Letters: dewitt (3 July 1672, scan 140), may1672 (7/17 May 1672, scan 110), june1672 (21 June 1672, scan 129),
feb1672dup (duplicate of the letter of Hannover, 9 February 1672, scans 33-34). Clear words in a transcription stand in [ ] and are dropped."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
DOCS = ['dewitt', 'may1672', 'june1672', 'feb1672dup']
SOURCES = {'key': 'key.tsv', 'transcription': [f'transcription_{d}.txt' for d in DOCS], 'reading': [f'reading_{d}.md' for d in DOCS]}


def key():
    rows = (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]
    return dict(r.split('\t')[:2] for r in rows if r)


def words(doc='dewitt'):
    """Cipher words: lists of (sign, doubtful). '=' at a line end joins two lines; rr is one sign (w); [clear] is dropped."""
    text = ''
    for ln in (HERE / f'transcription_{doc}.txt').read_text(encoding='utf-8').splitlines():
        if ln and not ln.startswith('#'):
            body = ln.split(' ', 1)[1] if doc == 'dewitt' else ln.split(' ', 2)[2]
            text += re.sub(r'\[[^\]]*\]', ' ', body).lower() + '\n'
    out = []
    for w in re.sub(r'=\s*', '', text).replace('~', '').split():
        out.append([(m[0], bool(m[1])) for m in re.findall(r'(rr|[a-z])(\??)', w)])
    return [w for w in out if w]


def mechanical():
    k = key()
    return [(d, [[(s, k[s]) for s, _ in w] for w in words(d)]) for d in DOCS]


def reading():
    return {d: (HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('\n\n', 1)[1] for d in DOCS}

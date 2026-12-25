"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with reading.md. Clear words { } are left out."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {'M1': ['e']}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def key():
    rows = [r.split('\t') for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    return {r[0]: r[1] for r in rows if len(r) > 1}


def lines():
    """(line label, signs) with the clear words removed; '[...]' = lost."""
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln.startswith('f7'):
            k, r = ln.split(' ', 1)
            yield k, re.sub(r'\{[^}]*\}', ' ', r).split()


def value(sign, k):
    v = k.get(sign)
    return None if v is None else '' if v == '-' else v.split('|')[0]


def mechanical():
    k = key(); out = {}
    for lab, s in lines():
        out.setdefault(lab[:4], []).extend([(x, value(x, k))] for x in s if x != '[...]')
    return list(out.items())


def reading():
    t = (HERE / 'reading.md').read_text(encoding='utf-8'); out = {}
    for part in t.split('## f. ')[1:]:
        lab, body = part.split('\n', 1)
        body = body.replace('[{tre}...]', '[...]')
        body = re.sub(r'\{\[[^\]]*\]\}|\{[^}]*\}', ' ', body)
        out['f' + lab.strip()] = re.sub(r'\[<[^\]]*>\]', '[...]', body)
    return out

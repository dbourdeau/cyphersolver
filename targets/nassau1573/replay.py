"""Replay adapter for docs/_replay.py: key.tsv applied to transcription_5549.txt, compared with reading_5549.md. Clear words { } are left out."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DOCS = ['5549']
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription_5549.txt'], 'reading': ['reading_5549.md']}


def key():
    rows = [r.split('\t') for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    return {r[0]: r[1] for r in rows if r[5] == 'fixed'}   # probable and open values are not used: they stay holes


def tokens(docs=DOCS, k=None):
    """(letter, line label, token, value): a clear passage has value None and starts with {; a null has ''; a number without a value has '?'."""
    k = k or key()
    for d in docs:
        for ln in (HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
            if not re.match(r'p\d', ln): continue
            lab, r = ln.split(' ', 1)
            for t in re.findall(r'\{[^}]*\}|\S+', r):
                if t[0] == '{':
                    yield d, lab, t, None
                    continue
                v = k.get(t, '?')
                if v == '-': v = ''
                yield d, lab, t, v


def mechanical():
    out = {}
    for d, lab, t, v in tokens():
        if v is not None: out.setdefault(d + ' ' + lab.split('.')[0], []).append([(t, None if v == '?' else v)])
    return list(out.items())


def reading():
    out = {}
    for d in DOCS:
        for part in (HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## p. ')[1:]:
            n, body = part.split('\n', 1)
            out[f'{d} p{n.strip()}'] = re.sub(r'(?<!\w)\[[^\]]*\](?!\w)', '[...]', re.sub(r'\{[^}]*\}', '', body))
    return out

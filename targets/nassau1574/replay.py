"""Replay adapter for docs/_replay.py: key.tsv applied to the transcriptions, compared with the readings. Clear words { } are left out.
One rule goes with the key: a name number carries its article ("le roi de France"), which is not repeated after "du" or "au"."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DOCS = ['4610', '4611', '4616']
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': [f'transcription_{d}.txt' for d in DOCS], 'reading': [f'reading_{d}.md' for d in DOCS]}


def key():
    rows = [r.split('\t') for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    return {r[0]: r[1] for r in rows if r[5] == 'fixed'}   # probable and open values are not used: they stay holes


def tokens(docs=DOCS, k=None):
    """(letter, line label, token, value): a clear passage has value None and starts with {; a null has ''; a number without a value has '?'."""
    k = k or key()
    for d in docs:
        tail = ''
        for ln in (HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
            if not re.match(r'p\d', ln): continue
            lab, r = ln.split(' ', 1)
            for t in re.findall(r'\{[^}]*\}|\S+', r):
                if t[0] == '{':
                    yield d, lab, t, None
                    tail = ' ' + t[1:-1]; continue
                v = k.get(t, '?')
                if v == '-': v = ''
                if len(v) > 1 and v.startswith('le ') and tail[-2:] in ('du', 'au'): v = v[3:]
                yield d, lab, t, v
                if v: tail += v


def mechanical():
    out = {}
    for d, lab, t, v in tokens():
        if v is not None: out.setdefault(d + ' ' + lab.split('.')[0], []).append([(t, None if v == '?' else v)])
    return list(out.items())


def reading():
    # a word wholly in brackets (a number without a value, or a name we infer) is a hole
    out = {}
    for d in DOCS:
        for part in (HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## p. ')[1:]:
            n, body = part.split('\n', 1)
            out[f'{d} p{n.strip()}'] = re.sub(r'(?<!\w)\[[^\]]*\](?!\w)', '[...]', re.sub(r'\{[^}]*\}', ' ', body))
    return out

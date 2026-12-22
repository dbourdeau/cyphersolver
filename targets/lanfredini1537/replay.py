"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with reading.md ({clear} words left out)."""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def _rows():
    k = {r.split('\t')[0]: r.split('\t')[1] for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln and ln[0] != '#':
            lab, s = ln.split('\t')
            for t in s.split():
                if t[0] != '{':
                    yield lab[0], t, k[t]


def mechanical():
    out = {}
    for lab, t, v in _rows():
        out.setdefault(lab, []).append([(t, {'-': '', '?': None}.get(v, v))])
    return list(out.items())


def reading():
    parts = (HERE / 'reading.md').read_text(encoding='utf-8').split('\n## ')[1:]
    return {p.split('\n')[0].strip(): re.sub(r'\{[^}]*\}', ' ', p.split('\n', 1)[1]) for p in parts}

"""Replay module for targets/macdonald1900_london2 (used by docs/_replay.py)."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'notices/img015_transcription.txt, notices/img017_transcription.txt, notices/img093_transcription.txt',
    'reading': 'notices/img015_reading.txt, notices/img017_reading.txt, notices/img093_reading.txt',
}

DOCS = ['img015', 'img017', 'img093']


def _load_key():
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        if not line.strip():
            continue
        parts = line.split('\t')
        key[parts[0]] = parts[1]
    return key


def _load_units(doc_id):
    groups = []
    for line in (HERE / 'notices' / f'{doc_id}_transcription.txt').read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        groups.extend(re.findall(r'\d{5}', line))
    digits = ''.join(groups)
    return [digits[i:i + 4] for i in range(0, len(digits), 4)]


def mechanical():
    key = _load_key()
    out = []
    for doc_id in DOCS:
        words = []
        for u in _load_units(doc_id):
            if len(u) < 4:
                words.append([(u, None)])
            else:
                val = key.get(u)
                if val == '.':
                    # Punctuation mark (full stop) carries no letters; pass over cleanly
                    words.append([(u, None)])
                else:
                    words.append([(u, val)])
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in DOCS:
        lines = [
            l.strip()
            for l in (HERE / 'notices' / f'{doc_id}_reading.txt').read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.strip().startswith('#')
        ]
        out[doc_id] = ' '.join(lines)
    return out

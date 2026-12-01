"""Adapter for docs/_replay.py: key_no93.tsv applied to transcription_no93_recheck.txt, against reading_no93.md."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {
    'key': 'key_no93.tsv',
    'transcription': 'transcription_no93_recheck.txt',
    'reading': 'reading_no93.md',
}
POLYPHONY = {}


def _load_key():
    key = {}
    with open(os.path.join(HERE, 'key_no93.tsv'), encoding='utf-8') as f:
        for line in f.read().splitlines()[1:]:
            if not line.strip() or (line.startswith('#') and '\t' not in line):
                continue
            tok, kind, val, _cnt, status, *_ = line.split('\t')
            if kind == 'null' or val == '-':
                key[tok] = ''
            elif status == 'open' or val == '?':
                key[tok] = None
            else:
                key[tok] = val
    return key


def mechanical():
    key = _load_key()
    units = []
    with open(os.path.join(HERE, 'transcription_no93_recheck.txt'), encoding='utf-8') as f:
        for raw in f:
            s = raw.strip()
            if not s or s.startswith('#'):
                continue
            for t in s.split():
                val = key.get(t)
                if val == '':
                    continue
                units.append((t, val))
    return [('no93', [units])]


def reading():
    with open(os.path.join(HERE, 'reading_no93.md'), encoding='utf-8') as f:
        txt = f.read()
    body = txt.split('## Reading', 1)[1]
    lines = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        # Remove clear closing dateline ⟨...⟩
        s = re.sub(r'⟨[^⟩]*⟩', ' ', s)
        # Convert open code groups (?abc in key_no93.tsv) to '#' (HOLE), keeping uncertain spelled words [?word] as '[word]' (marked)
        open_codes = {k for k, v in _load_key().items() if v is None}
        def _repl_q(m):
            inner = m.group(1)
            return f'[{inner}]'
        s = re.sub(r'\[\?([a-z0-9]+)\]', _repl_q, s)
        lines.append(s)
    return {'no93': ' '.join(lines)}

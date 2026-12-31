"""Adapter for docs/_replay.py: key_haslang_1742.tsv applied to transcription.txt.

Positional underline morphology from the glossed BayHStA London 205/206 training pages:
a trailing single underline ('_') truncates one final character (here 332='ans' -> 332_='an').
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key_haslang_1742.tsv',
    'transcription': 'transcription.txt',
    'reading': 'French reading in reading_en.md / word_ledger.tsv (in replay.py)',
}

# Token count of each word-group per transcription line (matches word_ledger.tsv)
WORDS = {
    'L01': [1, 1, 1, 1, 1, 2],
    'L02': [1, 1, 1, 1, 1, 1, 2],
    'L03': [2, 3, 3],
    'L04': [1, 1, 1, 1, 3],
}

READING = {
    'L01': 'leRoy Angleterre est toujours extreme pique',
    'L02': 'contre la France sur ce qui sest',
    'L03': 'passe lanne passee',
    'L04': '# a tout avec plaisir',
}


def _load_key(name):
    key = {}
    with open(os.path.join(HERE, name), encoding='utf8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or line.startswith('code\t'):
                continue
            parts = line.split('\t')
            key[parts[0].strip()] = parts[1].strip().replace(' ', '')
    return key


def _decode(tok, key):
    if tok.endswith('_'):
        base = key.get(tok[:-1])
        return base[:-1] if base and len(base) > 1 else None
    return key.get(tok)


def mechanical():
    key = _load_key(SOURCES['key'])
    out = []
    with open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            label, body = line.split(':', 1)
            toks = body.split()
            assert len(toks) == sum(WORDS[label]), label
            words, i = [], 0
            for n in WORDS[label]:
                words.append([(t, _decode(t, key)) for t in toks[i:i + n]])
                i += n
            out.append((label, words))
    return out


def reading():
    return dict(READING)

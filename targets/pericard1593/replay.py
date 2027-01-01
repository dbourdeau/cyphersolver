"""Key replay for the cipher parts of f. 152r (docs/_replay.py): key.tsv applied to the signs between [ ] in
transcription.txt, compared with the words between « » in reading.md. The four cover names have no value in the key."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
SPELLING = {'byllon': 'billon'}         # the same cover word, written in two ways
NAMES = r'\b(ADVENIAT|REGNUM|TUUM|FIAT)\b'


def text(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def key():
    """-> {sign: letter, or None for a cover name}"""
    rows = [l.split('\t') for l in text('key.tsv').splitlines() if l.count('\t') >= 4 and not l.startswith('sign\t')]
    return {r[0].lower(): (r[1] if r[2] == 'letter' else None) for r in rows}


def runs():
    """The cipher parts in order: [[sign, ...], ...]; line ends, full stops and blotted words are left out."""
    lines = [l[3:] for l in text('transcription.txt').splitlines() if re.match(r'\d\d ', l)]
    parts = re.findall(r'\[([^\]]*)\]', ' '.join(lines))
    return [[s.rstrip('?') for s in p.split() if s not in ('|', '.', '<del>')] for p in parts]


def mechanical():
    k = key()
    out = []
    for n, signs in enumerate(runs(), 1):
        pairs = [(s, k[SPELLING.get(s.lower(), s.lower())]) for s in signs]
        words, run = [], []
        for s, v in pairs:                  # a cover name is a word of its own
            if v is None:
                words += [run] if run else []
                words.append([(s, None)])
                run = []
            else:
                run.append((s, v))
        out.append(('run %d' % n, words + ([run] if run else [])))
    return out


def reading():
    body = text('reading.md').split('\n\n', 2)[2]
    parts = re.findall('«([^»]*)»', body)
    return {'run %d' % n: re.sub(NAMES, '[...]', p).replace('[?', '[') for n, p in enumerate(parts, 1)}

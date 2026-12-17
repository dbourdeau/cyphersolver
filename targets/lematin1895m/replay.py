"""Key replay for the M. M. / M. notices in Le Matin, 13 and 19 January 1895.

Adapter for docs/_replay.py: applies the substitution key of key.tsv to the printed cipher groups
of each notice (cipher_words.txt, in the order of transcription.txt) and compares the result with that notice's
quoted reading in reading.md. Word division is printed, so words are counted over cipher groups. Clear words are
passed through as anchors. Emendations of printing slips are marked with [ ] in the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv (mixed substitution)', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _read(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def _sections(name):
    out, cur = {}, None
    for line in _read(name).splitlines():
        if line.startswith('## '):
            cur = line[3:].split(' ')[0]
            out[cur] = []
        elif cur and line.strip():
            out[cur].append(line)
    return out


KEY = dict(l.split('\t') for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().splitlines()[1:] if l.strip())


def _dec(c):
    return KEY.get(c.lower(), '?')


def mechanical():
    groups = {}
    for line in _read('cipher_words.txt').splitlines():
        if line.strip() and not line.startswith('#'):
            d, g = line.split('\t')
            groups[d] = g.split()
    docs = []
    for d, lines in _sections('transcription.txt').items():
        todo = list(groups[d])
        words = []
        for w in ' '.join(lines).split():
            core = re.sub(r"^[^\w]+|[^\w]+$", '', w)
            if todo and core == todo[0]:
                todo.pop(0)
                words.append([(c.lower(), _dec(c)) for c in core if c.isascii() and c.isalpha()])
            elif core:
                words.append([(None, core)])
        assert not todo, (d, todo)
        docs.append((d, words))
    return docs


def reading():
    out = {}
    for d, lines in _sections('reading.md').items():
        quote = ' '.join(l[1:].strip() for l in lines if l.startswith('>'))
        out[d] = re.sub(r'\*\*([^*]+)\*\*\s*\[[^\]]+\]', r'\1', quote)
    return out

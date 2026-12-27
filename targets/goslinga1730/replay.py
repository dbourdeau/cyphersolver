"""Adapter for docs/_replay.py: the transcriptions under key_book.tsv (decode.py) against the *_reading.md files, passage by passage: the numbers
between two pieces of clear text against the ⟦ ⟧ at the same place. The number of passages must agree. Clear text is not counted.

One rule is declared: the book writes names with their article ("de Keijser"). If the word before it, in clear or in numbers, already is or ends in
an article (or is "voornaamste"), the article of the book is not expected in the reading."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d, count as _c
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key_book.tsv', 'transcription': [x + '_transcription.txt' for x in _d.DOCS], 'reading': [x + '_reading.md' for x in _d.DOCS]}


def mechanical():
    out = []
    for doc in _d.DOCS:
        sizes = [len(r[1].split()) for r in _c.rows(doc)]
        groups, prev, left, word = [[]], '', 0, None
        for _, kind, t, v in _d.tokens(doc):
            if kind == 'table':
                continue
            if kind == 'clear':
                groups.append([]); prev = v
                continue
            if not left:
                left, word = sizes.pop(0), []
                groups[-1].append(word)
            elif not groups[-1]:            # a word whose parts stand on both sides of clear text
                word = []; groups[-1].append(word)
            if kind == 'word' and prev.lower().split()[-1] in ('de', 'der', 'den', 'het', 'voornaamste'):
                v = re.sub(r'^(de|het) ', '', v)
            word.append((t, None if v in (_d.BLANK, _d.LOST) else v))
            left -= 1; prev = v
        out += [('%s/%d' % (doc, i), g) for i, g in enumerate((g for g in groups if g), 1)]
    return out


def reading():
    out = {}
    for doc in _d.DOCS:
        with open(os.path.join(HERE, doc + '_reading.md'), encoding='utf-8') as f:
            text = re.sub(r'⟧[\s.,;:]*⟦', ' ', ''.join(l for l in f if not l.startswith('#')))
        out.update(('%s/%d' % (doc, i), p) for i, p in enumerate(re.findall(r'⟦(.*?)⟧', text, re.S), 1))
    assert set(out) == {a for a, _ in mechanical()}, sorted(set(out) ^ {a for a, _ in mechanical()})
    return out

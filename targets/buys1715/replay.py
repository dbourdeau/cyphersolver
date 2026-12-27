"""Adapter for docs/_replay.py: the transcriptions under key.tsv (decode.py) against the *_reading.md files. A word number is one word, a run of letter
numbers is one word. The comparison goes passage by passage: the numbers between two pieces of clear text on the sheet against the ⟦ ⟧ at the same place in
the reading, cut again at every number that corrections.tsv corrects and at the word in [ ] that stands for it. The number of passages must agree. Clear text
is not counted."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': [x + '_transcription.txt' for x in _d.DOCS], 'reading': [x + '_reading.md' for x in _d.DOCS]}


def mechanical():
    out = []
    for doc in _d.DOCS:
        groups, run, n = [[]], None, 0
        fixed = {i for i, _, _, c in _c.rows(doc) if c}
        for _, k, t, v, tab in _d.tokens(doc):
            if k == 'clear':
                groups.append([])
            elif k == '(':
                run = []
            elif k == ')':
                groups[-1].append(run); run = None
            elif k == 'letter':
                run.append(('%s:%s' % (tab, _d.bare(t)), v))
            elif k == 'word':
                n += 1
                w = [(_d.bare(t) or '?', v)]
                if n in fixed:
                    groups += [[w], []]
                else:
                    groups[-1].append(w)
        out += [('%s/%d' % (doc, i), g) for i, g in enumerate((g for g in groups if g), 1)]
    return out


def reading():
    out = {}
    for doc in _d.DOCS:
        with open(os.path.join(HERE, doc + '_reading.md'), encoding='utf-8') as f:
            text = ''.join(l for l in f if not l.startswith('#'))
        words = {c['word'] for _, _, _, c in _c.rows(doc) if c} or {'-'}
        cut = r'((?<!\S)\[(?:%s)\](?=\s|$|e\b))' % '|'.join(map(re.escape, sorted(words, key=len, reverse=True)))
        parts = [p.strip() for g in re.findall(r'⟦(.*?)⟧', text, re.S) for p in re.split(cut, g) if p.strip()]
        out.update(('%s/%d' % (doc, i), p) for i, p in enumerate(parts, 1))
    assert set(out) == {a for a, _ in mechanical()}, sorted(set(out) ^ {a for a, _ in mechanical()})
    return out

"""Adapter for docs/_replay.py: key.tsv on the signs of words_626.tsv and words_627.tsv against the two readings."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import itertools
import decode
DIVIDED = True
POLYPHONY = {u: v[1:] for u, v in decode.KEY.items() if len(v) > 1}
SOURCES = {'key': 'key.tsv', 'transcription': 'words_626.tsv', 'reading': 'reading.md'}


def mechanical():
    """A sign with several values (17 is m or f; eight word signs change their ending) is passed with the value that the word
    needs. A word that the figures do not give is passed without values, so the aligner cannot move it."""
    out = []
    for copy in (626, 627):
        doc = []
        for w in decode.words(copy):
            us = decode.signs(w)
            r = w['reading'].replace('_', '')
            if w['status'] == 'no':
                doc.append([(u, None) for u in us] or [('-', None)])
            else:
                doc.append(list(zip(us, next(c for c in itertools.product(*(decode.KEY[u] for u in us)) if ''.join(c) == r))))
        out.append((f'413-{copy}', doc))
    return out


def reading():
    """[word] is counted as unread."""
    out = {}
    for copy, name in ((626, 'reading.md'), (627, 'reading_627.md')):
        with open(os.path.join(HERE, name), encoding='utf-8') as f:
            t = ' '.join(l.strip() for l in f if l.strip() and not l.startswith('#'))
        t = re.sub(r"(?i)uostra eccellenza", 'uostraeccellenza', t).replace("'", ' ')
        out[f'413-{copy}'] = re.sub(r'\[[A-Za-z]+\]', '[..]', t)
    return out

"""Adapter for docs/_replay.py: key.tsv on the words of words.tsv against reading.md."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = True
POLYPHONY = {c: v[1:] for c, v in decode.KEY.items() if len(v) > 1}
SOURCES = {'key': 'key.tsv', 'transcription': 'words.tsv', 'reading': 'reading.md'}


def mechanical():
    """Four cipher letters have two values (e, i, o, u) (key.tsv). Where words.tsv has a word that the key allows letter for letter,
    each of them is passed with the value used there; in every other word it is passed with its first value.
    Under the first values alone 29 of the 54 words are exact (see NOTES.md)."""
    out = []
    for w in decode.WORDS:
        c = decode.letters(w['cipher'])
        p = decode.letters(w['reading']) if decode.exact(w['cipher'], w['reading']) else None
        unread = re.fullmatch(r'\[.*\]', w['reading'])   # me, Rm, naux: passed without a value, so the aligner cannot move them
        out.append([(x, None if unread else p[i] if p else decode.KEY.get(x, [None])[0]) for i, x in enumerate(c)])
    return [('1891-06-20', out)]


def reading():
    """A word supplied whole, [the] or [many], counts as unread."""
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        t = ' '.join(l.strip() for l in f if l.strip() and not l.startswith('#')).replace('——', '').replace('—', ' ').replace('&', ' ')
    return {'1891-06-20': re.sub(r'\[[a-z]{2,}\](?= )', '[..]', t)}

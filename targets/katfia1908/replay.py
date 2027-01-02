"""Adapter for docs/_replay.py: key.tsv on the words of words.tsv against reading.md."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'words.tsv', 'reading': 'reading.md'}


def mechanical():
    """A doubtful letter is passed in the shape that the word needs. A word that is not exact is passed without values, so the
    aligner cannot move it."""
    out = []
    for r in decode.rows('words.tsv')[1:]:
        _, c, _, w, s = r.split('\t')
        c = [re.findall('[a-z]', m) for m in re.findall(r'\{[^}]*\}|[a-z]', c)]
        out.append([(x[0], None) for x in c] if s == 'no' else [(next(a for a in x if decode.KEY[a] == ch), ch) for x, ch in zip(c, w)])
    return [('HIL-64-214', out)]


def reading():
    """[word] counts as unread."""
    t = ' '.join(decode.rows('reading.md'))
    return {'HIL-64-214': re.sub(r'\[[A-Za-z]+\]', '[..]', t)}

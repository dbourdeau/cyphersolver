"""Adapter for docs/_replay.py: decode.py's vowel-mask KEY applied to transcription.txt, against reading.txt, as one run.

The decode rule is decode.py's: the marks - i x . stand for a e i o, u is u, consonants are written plain (the system
masks only the vowels, so the consonants are clear letters of the cipher, not key values written in), capital X is a
real letter x, and "V.E." is written in clear (kept as an anchor). In the transcription [?] is a sign not read and a
bracketed group ([r], [-], [icurs]) letters the transcriber could not read; both are open (one unit with no value).
The dateline, in clear, is left out on both sides. reading.txt runs in sentences that do not follow the 22 lines
(words are split at line ends: "c.mb / xn-cx.n"), so the page is one run (the text under its "## Reading" heading); in it [?] is a hole and any other [x] a
marked supply. The cipher marks word division, so words are counted over cipher words.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'decode.py (KEY)', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}


def _key():
    src = open(os.path.join(HERE, 'decode.py'), encoding='utf8').read()
    ns = {}
    exec(re.search(r'^KEY = .*$', src, re.M).group(), ns)
    return ns['KEY']


def mechanical():
    KEY, words = _key(), []
    for l in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        if l[:1] != 'L':
            continue
        for w in l.rstrip('\n').partition(' ')[2].split():
            if w in ('V.E.', 'S.'):
                words.append([(None, w)]); continue
            word = []
            for t in re.findall(r'\[[^\]]*\]|.', w):
                if t.startswith('['):
                    word.append((t, None))
                elif t.isalpha() or t in KEY:
                    word.append((t, 'x' if t == 'X' else KEY.get(t, t)))
            if word:
                words.append(word)
    return [('I-2.5.340.1', words)]


def reading():
    t = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read().split('## Reading', 1)[-1]
    t = re.sub(r'⟨[^⟩]*⟩', ' ', t)
    t = re.sub(r'\[\?\]', ' # ', t)
    return {'I-2.5.340.1': ' '.join(t.split())}

"""Adapter for docs/_replay.py: decode.py's table M applied to codes.txt, against texts/f156_reading.md, as one run.

The decode rule is decode.py's: one shape code, one letter (table M). The line-end filler w (the sign Lasry left
unknown, NOTES "The system") carries no letter and is skipped; X (the unknown signs of the date line) and ? (an
illegible sign) are open. The sign codes are shapes, not key values (d = s, e = m, g = t, 3 = a ...). The key's own
homophones, declared in the NOTES table and in the reading's rules, are POLYPHONY: 3 (the sign ʒ) is a and u/v, f
(long s) is f and s, + (the cross) is p and, as the small cross, e. The reading is word-divided by sense and runs in
paragraphs, so the letter is one run (label "f156"), and the postscript (codes 249_ps1-2, written beside the text)
is moved to the end, where the reading places it. The stretches listed in doubtful.txt (counted unread in
fraction_read) are open on this side, as the reading has them as [...]. A letter i written in codes.txt (247_17,
"coddi") is not a code of the table and stays open. In the reading [...] is a hole (the doubtful.txt stretches and the
date numerals); [word] is a word the figures give that does not resolve, and [?word] a word resting on the other
member of the tall/small cross pair: both keep the key's letters, so they compare as they stand. The cipher spaces
do not always fall at word ends ("dicre monae"), so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {'3': ['u'], 'f': ['s'], '+': ['e']}
SOURCES = {'key': 'decode.py (M)', 'transcription': 'codes.txt', 'reading': 'texts/f156_reading.md'}


def _table():
    src = open(os.path.join(HERE, 'decode.py'), encoding='utf8').read()
    ns = {}
    exec(re.search(r'^M=\{.*\}$', src, re.M).group(), ns)
    return ns['M']


def mechanical():
    M = _table()
    doubt = {}
    for line in open(os.path.join(HERE, 'doubtful.txt'), encoding='utf8'):
        if not line.startswith('#') and '\t' in line:
            k, st = line.rstrip('\r\n').split('\t')
            doubt[k] = st
    main, ps = [], []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        if line.startswith('#') or not line.strip():
            continue
        k, _, c = line.strip().partition(' ')
        lo = hi = -1
        if k in doubt:                                      # a doubtful stretch: unread, open on our side too
            lo = c.index(doubt[k]); hi = lo + len(doubt[k])
        for i, ch in enumerate(c):
            if ch in ' w':                                  # w: the line-end filler, no letter
                continue
            v = None if lo <= i < hi else M.get(ch)
            (ps if '_ps' in k else main).append((ch, None if v in (None, '<?>', '?') else v))
    return [('f156', [main + ps])]


def reading():
    t = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read().split('## Reading', 1)[1]
    t = t.replace('Postscript:', ' ')
    return {'f156': ' '.join(t.split())}

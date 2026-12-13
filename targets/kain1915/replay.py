"""Adapter for docs/_replay.py: key.tsv (reading key) applied to transcription.txt, against reading.md.

The decode rule is decode.py's: 340 figures, the indicator group 16193 left out, one figure of the run 7 1 1 1 1 7
removed at the parity break, the rest read in pairs (row 1-3, column 1-9), and the two red-ink corrections of the
page applied. The cipher runs on without word division, so words are counted over the reading. Cell 36 has no value
in key.tsv (its one occurrence is the figure the red ink corrects); with the correction it is cell 12 = C.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
POLYPHONY = {}
CORR = {156: '2', 224: '2'}  # 0-based figure positions of the two red-ink corrections


def mechanical():
    key = {}
    for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        f = l.split('\t')
        key[f[0]] = f[1]
    lines = [l for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8').read().splitlines()
             if l and not l.startswith('#')]
    digits = list(''.join(''.join(lines).split()))
    for i, v in CORR.items():
        digits[i] = v
    d = ''.join(digits)
    s = d[5:49] + d[50:]
    cells = [s[i:i + 2] for i in range(0, len(s) - 1, 2)]
    word = [(c, key.get(c)) for c in cells]
    return [('kain', [word])]


def reading():
    txt = open(os.path.join(HERE, 'reading.md'), encoding='utf8').read()
    block = txt.split('\n\n')[1] if False else None
    start = txt.index('> [...] und')
    end = txt.index('English:')
    t = txt[start:end].replace('>', ' ').replace('*', '')
    # the three unread words, each hole sized to the letters of its word (EDE, HAHHAH, DJEFALSADEH)
    for n in (3, 6, 11):
        t = t.replace('[...]', ' ' + '#' * n + ' ', 1)
    # the same three emendations, with each bracket spanning the whole doubled stretch, so that the alignment cannot
    # pair the key's letter with the bracketed copy (Zwisch[enf]al[l] = Zwisch[enfall], eingetrof[f]en, Telegram[m])
    for a, b in (('Zwisch[enf]al[l]', 'Zwisch[enfall]'), ('eingetrof[f]en', 'eingetro[ff]en'), ('Telegram[m]', 'Telegra[mm]')):
        assert a in t, a
        t = t.replace(a, b)
    return {'kain': t}

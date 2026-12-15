"""Adapter for docs/_replay.py: key.json applied to transcription_<REC>.txt, against reading_<REC>.md, each letter as
one run (the cipher has no word division).

The key gives one value per sign; nulls (value "") read as nothing and are left out; a sign the key has no value for
(olo, phi, B6, rare shapes) is an open code. The look-alike signs that the scans do not separate are read from a set
(NOTES.md, Cipher and key); they are declared in POLYPHONY. Q standing alone, read as a null in some places of R5503,
is not a same-place substitution and shows as a difference.
In the reading: clear text in { } is left out, sign names in « » (nulls, also inside a word) are dropped (the transcription has no clear text), ( ) holds
nulls and is dropped, [ ] unread letters are holes, and a conjecture <word: letters> or <word> is a marked emendation.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {'+': ['o', 'i'], 't': ['i', 'a'], 'p': ['u'], 'E': ['t'], 'e': ['f'], 'q': ['i', 'm'], 'o': ['u'],
             'L': ['h'], '1': ['h'], 'r': ['a'], '3': ['m'], 'd': ['o'], 'D1': ['t'], '4': ['m'], 'h': ['i'], 'y': ['q'], 'pp': ['l']}
RECS = ['R5502', 'R5503', 'R5504', 'R5505', 'R5506', 'R5514', 'R5515', 'R5517', 'R5518']
SOURCES = {'key': 'key.json', 'transcription': 'transcription_<REC>.txt', 'reading': 'reading_<REC>.md'}


def mechanical():
    key = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf-8'))
    out = []
    for r in RECS:
        word = []
        for l in open(os.path.join(HERE, f'transcription_{r}.txt'), encoding='utf-8'):
            if l.startswith('##'):
                continue
            for t in l.split():
                if t == '|':
                    continue
                v = key.get(t)
                if v == '':
                    continue
                word.append((t, v))
        out.append((r, [word]))
    return out


def reading():
    res = {}
    for r in RECS:
        t = open(os.path.join(HERE, f'reading_{r}.md'), encoding='utf-8').read().split('\n', 1)[1]
        t = re.sub(r'\{[^}]*\}', ' ', t)
        t = re.sub(r'«[^»]*»', '', t)
        t = re.sub(r'\([^)]*\)', '', t)
        t = re.sub(r'\[[^\]]*\]', ' # ', t)
        t = re.sub(r'<([^:>]*):[^>]*>', r'[\1]', t)
        t = re.sub(r'<([^>]*)>', r'[\1]', t)
        res[r] = ' '.join(t.split())
    return res

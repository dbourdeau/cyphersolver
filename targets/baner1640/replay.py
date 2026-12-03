"""Adapter for docs/_replay.py: key.json and key_codeletters.tsv applied to ct_neal.txt, against APUG568-239_reading.md,
the letter as one run.

The decode rule is decode.py's: a two-digit number is the letter key.json gives it; a three-digit number is a code
word, read as a letter where key_codeletters.tsv gives one (766 w, 770 m, 772 f, 778 f, 783 g) and an open code
otherwise. The tokens inside decode.py's UNREAD spans (the corrupt name in S2, "eisen o vi rechte", "o ?" and the
stray e in S5, which the reading prints as […] or [?]) are holes, one per span. decode.py's EMEND (93 read n in Schlesien) is an emendation, not the key, so it is not applied. The seven
cipher spans S1-S7 run on into the clear text, so the letter is one run and words are counted over the reading. In
the reading the clear words in ⟨ ⟩ are left out (the transcription has no clear text), a code kept as [nnn] and
[…] and [?] are holes, [x] and [?x] are marked. The reading keeps the five letter codes as [nnn], so they count as
unread, not as differences.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json, key_codeletters.tsv', 'transcription': 'ct_neal.txt', 'reading': 'APUG568-239_reading.md'}


def mechanical():
    key = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf-8'))
    for l in open(os.path.join(HERE, 'key_codeletters.tsv'), encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if p[0].isdigit():
            key[p[0]] = p[1]
    src = open(os.path.join(HERE, 'decode.py'), encoding='utf-8').read()
    ns = {}
    exec(src[src.index('UNREAD = {'):src.index('# emendations')], ns)             # decode.py's unread spans
    word = []
    for l in open(os.path.join(HERE, 'ct_neal.txt'), encoding='utf-8'):
        if l.startswith('S'):
            p = l.split()
            spans = ns['UNREAD'].get(p[0], [])
            for i, t in enumerate(p[1:]):
                sp = [ab for ab in spans if ab[0] <= i <= ab[1]]
                if not sp:
                    word.append((t, key.get(t)))
                elif i == sp[0][0]:                       # one hole per span, as the reading's […]
                    word.append((' '.join(p[1 + sp[0][0]:2 + sp[0][1]]), None))
    return [('f239', [word])]


def reading():
    t = open(os.path.join(HERE, 'APUG568-239_reading.md'), encoding='utf-8').read()
    t = t[t.index('## Reading') + len('## Reading'):]
    t = re.sub(r'⟨[^⟩]*⟩', ' ', t)
    t = re.sub(r'\[\d{3}\]|\[\?\]', '#', t)
    return {'f239': ' '.join(t.split())}

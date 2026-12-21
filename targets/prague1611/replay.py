"""Key replay adapter for prague1611 (docs/_replay.py). AI agent of ours (Claude Opus 5.5), 18 Dec 2026.

mechanical(): each cipher word of reading/letterN_words.tsv, sign by sign, with the value key/key.tsv gives the sign
(the table frozen on letter 1); a code number is one unit whose value is the one key/key.tsv and scripts/words.py give
it (code 15 and the Prague sign, which the frozen table lacks, have none; the two signs the decipherer took as code 7
are given its value); clear words are anchors.
reading(): reading/letterN_de_words.txt, the reading as published (brackets mark words the key does not give).
"""
import csv, os, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key/key.tsv', 'transcription': 'transcriptions/cipher_settled.txt (as reading/letterN_words.tsv)',
           'reading': 'reading/letterN_de_words.txt'}
CODES = {'3': 'Kaiser', '6': 'König', '7': 'E. F. D.', '8': 'Erzherzog Leopold', '9': 'Haus Österreich',
         '11': 'Landgraf von Leuchtenberg'}          # as scripts/words.py writes them; 15 and the Prague sign are open


def _key():
    k = {}
    for line in open(os.path.join(HERE, 'key', 'key.tsv'), encoding='utf-8'):
        if line.startswith(('#', 'sign', 'code')):
            continue
        sign, val = line.rstrip('\n').split('\t')[:2]
        k[unicodedata.normalize('NFC', sign)] = val
    return k


def _signs(word):
    out = []
    for c in unicodedata.normalize('NFC', word):
        if unicodedata.category(c) == 'Mn' and out:
            out[-1] += c
        else:
            out.append(c)
    return [unicodedata.normalize('NFC', s) for s in out]


def mechanical():
    key = _key()
    out = []
    for L in (1, 2, 3):
        words = []
        for r in csv.DictReader(open(os.path.join(HERE, 'reading', f'letter{L}_words.tsv'), encoding='utf-8'),
                                delimiter='\t'):
            st, cw = r['status'], r['cipher']
            if st == 'clear':
                if r['reading']:
                    words.append([(None, r['reading'])])
            elif st == 'code':
                words.append([(cw, CODES.get(cw))])
            elif st == 'code_probable':          # a sign the decipherer took as code 7 (E. F. D.)
                words.append([(cw, CODES['7'])])
            elif st == 'decipherment':           # the Prague sign: not in the frozen table
                words.append([(cw, None)])
            else:
                words.append([(s, key.get(s)) for s in _signs(cw)])
        out.append((f'letter {L}', words))
    return out


def reading():
    return {f'letter {L}': open(os.path.join(HERE, 'reading', f'letter{L}_de_words.txt'), encoding='utf-8').read()
            for L in (1, 2, 3)}

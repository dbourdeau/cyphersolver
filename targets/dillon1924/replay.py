"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md. The cipher does not divide words;
the letters that fill up the last group (status filler in words.tsv) are left out."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
POLY = False   # True: the sign is named with the number of its alphabet
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    K, W, out = decode.key(), decode.table('words.tsv'), []
    for t, R in decode.runs().items():
        u = []
        for n, r in enumerate(R, 1):
            k = len(r) - sum(len(w['cipher'].split()) for w in W if w['text'] == t and w['run'] == str(n) and w['status'] == 'filler')
            u += [(f'{i % 5 + 1}{c}' if POLY else c, decode.value(K, t, i, c)) for i, c in enumerate(r[:k])]
        out.append((t, [[x] for x in u]))
    return out


def reading(): return {t: ' '.join(w) for t, w in decode.readings().items()}

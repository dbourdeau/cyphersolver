"""Adapter for docs/_replay.py: the vowel-shift rule of decode.py applied to ciphertext.txt, against colophon_reading.md.

The decode rule is decode.py's: each vowel is written as the next letter (a->b, e->f, i->k, o->p, u->x) and consonants
stand for themselves; the rubricated initial A of "Anno" is not enciphered (clear, kept to anchor). The unit is one cipher
letter. Cipher b, f and p are two-valued under the rule itself (b = a or b, f = e or f, p = o or p; NOTES "The rule"):
the vowel is given as the value and the consonant is declared in POLYPHONY. k and x are i and u only (decode.py).
Word division is kept, so words are counted over cipher words. Only the f. 19v colophon is replayed: the six signs of
the f. 1r slip are unread and have no key.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'decode.py (vowel shift)', 'transcription': 'ciphertext.txt', 'reading': 'colophon_reading.md'}
SHIFT = {'b': 'a', 'f': 'e', 'k': 'i', 'p': 'o', 'x': 'u'}
POLYPHONY = {'b': ['b'], 'f': ['f'], 'p': ['p']}     # the rule's own second values (decode.py AMBIG)


def mechanical():
    text = open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8').read()
    words = []
    for i, w in enumerate(text.replace('-\n', '').split()):
        word = []
        for j, c in enumerate(w):
            if i == 0 and j == 0 and c == 'A':           # the rubricated initial is not enciphered
                word.append((None, c))
            else:
                word.append((c.lower(), SHIFT.get(c.lower(), c.lower())))
        words.append(word)
    return [('f19v', words)]


def reading():
    t = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    return {'f19v': ' '.join(t.split('## Reading')[1].split())}

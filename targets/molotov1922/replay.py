"""Key replay for docs/_replay.py: the key output of every word beside the word as read (words.tsv).
The shared aligner knows Latin letters only, so each Russian letter stands as two Latin letters."""
import re
import apply_key as k

DIVIDED, POLYPHONY = False, {}
SOURCES = dict(key='key.tsv', transcription='transcription.txt, raised.tsv', reading='words.tsv')
ALPHABET = 'АБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЩЬЫЮЯ'


def latin(s):
    return ''.join('abcdefgh'[ALPHABET.index(c) // 8] + 'klmnopqr'[ALPHABET.index(c) % 8] if c in ALPHABET else c for c in s)


def words():
    return [(f'word {i}', w) for i, w in enumerate((w for w in k.words() if w[1] not in ',.'), 1)]


def mechanical():
    return [(label, [[(p, None if k.KEY[p] == '?' else latin(k.KEY[p])) for p in w[0]]]) for label, w in words()]


def reading():
    return {label: latin(w[2]) for label, w in words()}

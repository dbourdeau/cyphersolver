"""Key replay for the B. B. notice in Le Matin, 19 August 1895 (catalogue 9658).

Adapter for docs/_replay.py: applies the Caesar shift of decrypt.py (plain a = cipher p) to the cipher words of
transcription.txt (the words listed in cipher_words.txt) and compares the result with reading.md's quoted text.
Word division is printed, so words are counted over cipher words. Clear words are passed through as anchors.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'decrypt.py (shift 15)', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
SHIFT = 15


def _read(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def mechanical():
    cipher = set(_read('cipher_words.txt').split())
    lines = [l for l in _read('transcription.txt').splitlines() if l.strip() and not l.startswith('#')]
    words = []
    for w in re.findall(r"[^\W\d_]+", ' '.join(lines)):
        if w in cipher:
            words.append([(c.lower(), chr((ord(c.lower()) - 97 - SHIFT) % 26 + 97)) for c in w])
        else:
            words.append([(None, w)])
    return [('1895-08-19', words)]


def reading():
    quote = ' '.join(l[1:].strip() for l in _read('reading.md').splitlines() if l.startswith('>'))
    quote = re.sub(r'\*\*([^*]+)\*\*\s*\[[^\]]+\]', r'\1', quote)
    return {'1895-08-19': quote}

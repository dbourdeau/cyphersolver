# -*- coding: utf-8 -*-
"""Replay adapter for famars1701 (docs/_replay.py)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription/famars1701.txt',
    'reading': 'reading.md',
}
ALPH = 'abcdefghiklmnopqrstuwxyz'

def _load_key():
    base = {}
    shifts = {}
    words = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            parts = line.rstrip('\n').split('\t')
            if len(parts) < 3:
                continue
            code, val, cat = parts[0], parts[1], parts[2]
            if cat == 'letter_base':
                base[int(code)] = int(val.split('=')[1])
            elif cat == 'shift_indicator':
                shifts[int(code)] = int(val.split('=')[1].rstrip('>'))
            elif cat in ('overbar_word', 'tilde_word'):
                words[code] = val
    return base, shifts, words

def mechanical():
    base, shifts, words = _load_key()
    path = os.path.join(HERE, 'transcription', 'famars1701.txt')
    cur_k = None
    units_words = []
    cur_word = []
    def flush():
        if cur_word:
            units_words.append(list(cur_word))
            cur_word.clear()
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            for tok in line.split():
                if tok in words:
                    flush()
                    units_words.append([(tok, words[tok])])
                else:
                    x = int(tok)
                    if x in shifts:
                        flush()
                        cur_k = shifts[x]
                    elif x in base and cur_k is not None:
                        cur_word.append((tok, ALPH[(base[x] + cur_k) % 24]))
                    else:
                        flush()
                        units_words.append([(tok, None)])
    flush()
    return [('famars1701', units_words)]

def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    m = re.search(r'^## famars1701 —.*?```text\n(.*?)\n```', text, re.S | re.M)
    return {'famars1701': m.group(1)}

# -*- coding: utf-8 -*-
"""Decrypt Cardinal Soglia -> nuncio Viale Prela, Rome 15 June 1848 (L'Italia del Popolo, 30 June 1848).
System: digit 5 = word separator; 2-digit groups from digits {0,1,2,3,4,6,7,9} = letters/syllables (homophonic);
8XXX = one-part (alphabetical) code words; a lone 1/2/3/4 between separators = , ; : .
Usage: python decode.py            (plaintext, unknown code words as [8xxx])
       python decode.py --guess    (fill unresolved code words with the guesses in CODE_GUESS)"""
import sys, re
import json, os
# The key lives in key.json (dinomes and the firm code words) and key_context.json (code words read from context,
# grade I). 10 Dec 2026: this script used to carry its own copy, which had drifted from key.json (44, 60, 8429, 8247).
_HERE = os.path.dirname(os.path.abspath(__file__))
_K = json.load(open(os.path.join(_HERE, 'key.json'), encoding='utf-8'))
DIN = {c: v for c, v in _K.items() if not c.startswith('8')}
CODE = {c: v.strip('[]') for c, v in _K.items() if c.startswith('8')}
CODE_GUESS = {c: v.strip('[]') for c, v in json.load(open(os.path.join(_HERE, 'key_context.json'), encoding='utf-8')).items()}
PUNCT = {'1':',','2':';','3':':','4':'.'}
def load():
    s = open(os.path.join(_HERE, 'ct2.txt')).read().strip()
    return s.replace('5190905990984466', '5190904990984466', 1)   # print error: 4 printed as 5 (cf. 2nd 'passaporti')
def decode(s, guess=False):
    code = dict(CODE, **(CODE_GUESS if guess else {}))
    words = []
    for r in s.split('5'):
        i, w = 0, ''
        while i < len(r):
            if r[i] == '8' and i + 4 <= len(r):
                c = r[i:i+4]; w += ('(' + code[c] + ')') if c in code else '[' + c + ']'; i += 4
            elif i + 2 <= len(r):
                w += DIN.get(r[i:i+2], '<' + r[i:i+2] + '>'); i += 2
            else:
                w += PUNCT.get(r[i], '{' + r[i] + '}'); i += 1
        words.append(w)
    return re.sub(' +', ' ', ' '.join(words)).replace(' ,', ',').replace(' .', '.').replace(' ;', ';').replace(' :', ':')
if __name__ == '__main__':
    print(decode(load(), '--guess' in sys.argv))

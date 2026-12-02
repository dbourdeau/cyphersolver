"""Adapter for docs/_replay.py: key.json's alphabet applied to ciphertext_rechecked.txt, against clair331_reading.md.

The decode rule is decode.py's literal one (reading_literal.txt): one sign, one alphabet value; D, Q and S2 have no
value in key.json (open codes). key.json's 13 local emendations are not applied: the reading prints each as a letter
in [ ], so they show as marked differences. The account is one run (the reading joins the sixteen cipher lines into
paragraphs). The clear amounts in the margin (Roman numerals with a raised m, "scuti", "[m/m notation]", the
"Somma" line) have no sign in the transcription and are left out of the reading. In the reading [D], [Q], [S2] are
holes; [partite] (the copy's "parutite") and [?dese] keep their letters in [ ] and compare as marked or as they stand.
The cipher writes no word division, so words are counted over the reading.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json (alphabet)', 'transcription': 'ciphertext_rechecked.txt', 'reading': 'clair331_reading.md'}


def mechanical():
    alpha = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf8'))['alphabet']
    word = []
    for s in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        if s.startswith('#'):
            continue
        for sign in s.split():
            word.append((sign, alpha.get(sign)))
    return [('clair331', [word])]


def reading():
    t = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read().split('## Reading', 1)[1]
    t = t.split('Somma:')[0]
    t = re.sub(r'\[(D|Q|S2)\]', ' # ', t)
    t = re.sub(r'\[m/m notation\]', ' ', t)
    t = re.sub(r'\b[MDCLXVI]+ᵐ?\s+scuti\b', ' ', t)
    t = re.sub(r'\bscuti\b', ' ', t)
    return {'clair331': ' '.join(t.split())}

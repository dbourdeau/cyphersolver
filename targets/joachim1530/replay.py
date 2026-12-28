"""Adapter for docs/_replay.py: fr3014/key.json applied to fr3014/ciphertext.txt, against fr3014/reading.md.

Since 28 Dec 2026 the text of record is the contemporary copy BnF Français 3014 f. 80r-v, which is complete. (Until then
the adapter compared key.json with the shorter Clairambault 331 copy; that result is in NOTES, "Key replay (1 Dec 2026)".)
One sign, one value. The 16 hand changes of fr3014/key.json are not applied: the reading prints each as a letter in [ ].
The code signs D, Q1 and S2 have a value (each met more than once); S8, Q4 and Qs occur once each, so they have none here
and are holes in the reading (⟨... ?⟩). The clear sums (Roman numeral with M above, "scuti", "Summa") are left out of both.
The manuscript leaves gaps between words; a word broken at a line end (",") is joined.
"""
import os, re, json

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fr3014')
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'fr3014/key.json', 'transcription': 'fr3014/ciphertext.txt', 'reading': 'fr3014/reading.md'}


def mechanical():
    key = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf8'))
    val = dict(key['alphabet'])
    val.update({k: c['meaning'] for k, c in key['codes'].items() if c['grade'] == 'I'})
    words, carry = [], None
    for s in open(os.path.join(HERE, 'ciphertext.txt'), encoding='utf8'):
        if s.startswith('#') or not s.strip():
            continue
        for w in s.split(':', 1)[1].split('|'):
            w = w.split()
            if w[0].startswith('{'):
                continue
            broken = w[-1] == ','
            word = (carry or []) + [(t, val.get(t)) for t in w if t != ',']
            carry = None
            if broken and w is not None and s.rstrip().endswith(','):
                carry = word
            else:
                words.append(word)
    return [('fr3014', words)]


def reading():
    t = open(os.path.join(HERE, 'reading.md'), encoding='utf8').read().split('## Reading', 1)[1]
    t = t.split('## In clear')[0].split('\n', 1)[1]
    t = re.sub(r'⟨[^⟩]*\?⟩', ' # ', t)
    t = re.sub(r'\b[MDCLXVI]+ᴹ\s*scuti', ' ', t).replace('Summa', ' ').replace('.\n', '\n')
    t = re.sub(r'[⟨⟩]', '', t)
    return {'fr3014': ' '.join(t.split())}

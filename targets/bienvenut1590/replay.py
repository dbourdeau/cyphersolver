"""Adapter for docs/_replay.py: the key slip f. 36r (key.txt) applied to the code numbers of the diplomatic
transcription texts/n23_transcription.md, against the reading texts/n23_decryption.md, as one run.

The letter is in clear except 26 code numbers (codes.txt). The decode rule is the slip's: one number, one name. A
code is a number followed by a point ("36.", "1."); the plain figures (8, 10000, 1000, 1200, written with a comma)
and the year 1590 are not codes, as in NOTES (14 Nov 2026 check). The slip gives two names for 15 and 17
("Les villes de l'Union, ou Provence & Daulphiné"; "Le Duc de Parme, ou Picardie"): the first is the value and the
second is in POLYPHONY (it scores as polyphony only where it has the same length, so these show as marked). The clear
text is kept to anchor the alignment: struck words (~~ ~~), [?] and the line numbers are dropped and expansions [ieu]
are kept; '&' is written 'et', as the reading expands it. In the reading, [f. 35r, 1] is a folio reference (dropped); every code is resolved in [brackets] (the
reading's header: "each is resolved in [brackets] from the key slip"), so a code name the reading writes otherwise
than the slip (an article dropped, "Monsieur" for "Monsr", "et" for "&") counts as marked. The two editorial headings
"[Ce qui suyt ...]" and "[Et apres en chiffre:]" are clear words of the transcription and lose their brackets.
(?) is dropped. The codes are names inside clear prose, so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.txt', 'transcription': 'texts/n23_transcription.md', 'reading': 'texts/n23_decryption.md'}


def _slip():
    key = {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        if line[:1].isdigit():
            n, v = line.rstrip('\n').split('\t')
            key[n] = [x.strip() for x in v.split(', ou ')]
    return key


POLYPHONY = {n: v[1:] for n, v in _slip().items() if len(v) > 1}


def mechanical():
    key = {n: v[0] for n, v in _slip().items()}
    word = []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        m = re.match(r'(35[rv])\.(\d\d) (.*)$', line.rstrip('\n'))
        if not m:
            continue
        s = re.sub(r'~~.*?~~', ' ', m.group(3))
        s = s.replace('[?]', ' ')
        s = re.sub(r'\[([^\]]*)\]', r'\1', s)              # expansions kept
        s = s.replace('&', ' et ')                         # the reading expands & silently (its header)
        for t in re.finditer(r'(?<![\d,])\b(\d+)\.(?!\d)|([^\d]+|\d+[,\s]?)', s):
            if t.group(1) and t.group(1) != '1590':
                word.append((t.group(1), key.get(t.group(1))))
            elif t.group(0).strip():
                word.append((None, t.group(0)))
    return [('n23', [word])]


def reading():
    text = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    body = text.split('## Reading', 1)[1]
    body = re.sub(r'\[f\. 35[rv], \d+\]', ' ', body)
    body = body.replace('(?)', ' ')
    body = re.sub(r'\[((?:Ce qui|Et apres)[^\]]*)\]', r'\1', body)
    return {'n23': ' '.join(body.split())}

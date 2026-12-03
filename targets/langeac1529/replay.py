"""Adapter for docs/_replay.py: Lasry's table "Avranches' cipher 1" (img/BnF_fr3083_f20.png, refinements in
texts/key.md) applied to texts/fr3083_no8_cipher_signs.txt, against the "Reading" section of fr3083_no8_langeac.md,
the cipher block as one run.

The transcription names each sign by the cell of Lasry's table its drawing matches, so the key's value is the cell's
letter: A1, A2 = a, E2 = e and so on; LL = ll, SS = ss, E2~ (macron) = en; I2 (the b with a tall stem) = i and
P2 (the b with a crossed stem) = p, as texts/key.md has them; a trailing '?' (doubtful sign) keeps the label. The
signs of Lasry's "Unknown" row (U2, U3, U4), a lone '?' and the three unidentified signs of l. 7 are open codes. Note
that the transcriber chose between A2 and V2, whose drawings are not told apart, by the context the reading needs.
{..} on a cipher line is clear text, kept as an anchor (with the reading's clear words there); [..] remarks are
left out. In the reading the cipher block runs from MONSEIGNEVR to DANGEREVSE; [3-4 signs unread], [E + crossed
sign] and [dict et?] are holes, the [clear] label is dropped; [CHER], [E], [EN] are the reader's supplements. The cipher has no word division, so
words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': "img/BnF_fr3083_f20.png (Lasry's table) + texts/key.md", 'transcription': 'texts/fr3083_no8_cipher_signs.txt',
           'reading': 'fr3083_no8_langeac.md'}
SPECIAL = {'LL': 'll', 'SS': 'ss', 'E2~': 'en'}


def _value(lab):
    lab = lab.rstrip('?')
    if lab in SPECIAL:
        return SPECIAL[lab]
    if not lab or lab.startswith('U'):
        return None
    m = re.fullmatch(r'([A-Z])[12]?', lab)
    return m.group(1).lower() if m else None


def mechanical():
    word = []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        if line.startswith('#') or '\t' not in line:
            continue
        body = line.split('\t', 1)[1]
        for m in re.finditer(r'\{([^}]*)\}|\[([^\]]*)\]|(\S+)', body):
            if m.group(1) is not None:
                for w in re.sub(r'\[[^\]]*\]', ' ', m.group(1)).split():
                    word.append((None, w))
            elif m.group(2) is not None:
                if m.group(2).startswith('three signs not identified'):
                    word.append(('l7-unidentified', None))
            else:
                word.append((m.group(3), _value(m.group(3))))
    return [('f21r', [word])]


def reading_runs():
    lines = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read().splitlines()
    a = next(i for i, l in enumerate(lines) if l.startswith('MONSEIGNEVR'))
    text, offs = '', []
    for n in range(a, len(lines)):
        t = lines[n]
        if n > a and not t.strip():
            break
        cut = t.find('DANGEREVSE.')
        if cut >= 0:
            t = t[:cut + len('DANGEREVSE.')]
        t = t.replace('[clear]', '       ')
        for pat in (r'\[3-4 signs unread\]', r'\[E \+ crossed sign\]', r'\[dict et\?\]'):
            t = re.sub(pat, lambda m: ' #'.ljust(len(m.group())), t)
        offs.append((n, len(text)))
        text += t + ' '
        if cut >= 0:
            break
    return {'f21r': (text, offs)}


def reading():
    return {k: v[0] for k, v in reading_runs().items()}

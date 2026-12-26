"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against the marked text in reading.md (between the
<!-- replay --> comments, one line per entry: 'entry | words').

The writer leaves gaps between words, so DIVIDED is True and each group (' / ' in transcription.txt) is one cipher word.
Each sign code is one unit; its value is the key's letter. Declared polyphony:
  * II is m or u, and {F} is p or f (key.tsv, other_value);
  * a place the readers left undecided, written [a|b] (likelier first), is one unit: its value is a's letter and the
    letters of the other alternatives are declared as its other values (same length only).
A run of four plain strokes (IIII) is one unit valued III + I ('ol'); the decoder tries every split, but all five runs sit
in unread groups, so the value is never compared. Signs with no value in the key are None (an unread group).
The proverb and phrase lines are entries like the others; column Q (plain handwriting) is not cipher and is not compared."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    k, other = {}, {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('sign\t') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        if p[1]:
            k[p[0]] = p[1]
            if p[2]:
                other[p[0]] = p[2].split('|')
    return k, other


KEY, OTHER = _key()


def _one(alt):
    """letter(s) of one alternative inside [a|b]; '_' joins two signs read as one place"""
    if re.fullmatch(r'I{4,}', alt):
        return None
    vals = [KEY.get(x) for x in alt.split('_')]
    return None if None in vals else ''.join(vals)


def _unit(tok):
    if re.fullmatch(r'I{4,}', tok):
        return 'o' + 'l' * (len(tok) - 3), []
    if tok.startswith('[') and tok.endswith(']'):
        alts = tok[1:-1].split('|')
        first = _one(alts[0])
        others = []
        for a in alts:
            for x in a.split('_'):
                pass
            v = _one(a)
            if v and v != first:
                others.append(v)
            if v and len(a.split('_')) == 1:
                others += [o for o in OTHER.get(a, []) if o != first]
        return first, sorted(set(others))
    return KEY.get(tok), OTHER.get(tok, [])


def entries():
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        lab, signs = line.rstrip('\n').split('\t')
        out.append((lab, [g.split() for g in signs.split(' / ')]))
    return out


def _poly():
    P = {k: list(v) for k, v in OTHER.items()}
    for _, groups in entries():
        for g in groups:
            for t in g:
                if t.startswith('['):
                    v, o = _unit(t)
                    if o:
                        P[t] = o
    return P


POLYPHONY = _poly()


def mechanical():
    out = []
    for lab, groups in entries():
        out.append((lab, [[(t, _unit(t)[0]) for t in g] for g in groups]))
    return out


def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    block = s.split('<!-- replay -->')[1].split('<!-- /replay -->')[0]
    R = {}
    for line in block.strip().splitlines():
        lab, text = line.split('|', 1)
        R[lab.strip()] = ' '.join(text.split())
    return R


if __name__ == '__main__':
    for lab, words in mechanical()[:5]:
        print(lab, ' / '.join(''.join(v or '?' for _, v in w) for w in words))
    print('polyphony declared for', len(POLYPHONY), 'units')

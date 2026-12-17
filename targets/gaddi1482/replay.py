"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt (XLIX 8, lines N1-N6), against
reading/xlix8_reading.md. The cipher runs on without word division; clear words of the letter are left out of both
sides except as alignment anchors. Each unread hole of the reading is replaced by one hole per sign it covers
(HOLE_SIGNS, counted from transcription.txt), so the aligner cannot slide a read word into a hole. Polyphonic signs (two or three values in key.tsv) are declared in POLYPHONY."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading/xlix8_reading.md'}


def _key():
    k = {}
    for ln in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if ln.startswith('#') or not ln.strip():
            continue
        t, v = ln.rstrip('\n').split('\t')[:2]
        k[t] = v.split('|')
    return k


KEY = _key()
POLYPHONY = {t: v[1:] for t, v in KEY.items() if len(v) > 1}
HOLE_SIGNS = {'block1': [6, 1, 17, 2], 'block2': [6, 1, 8]}
BLOCKS = {'block1': ('N1', 'N2', 'N3'), 'block2': ('N4', 'N5', 'N6')}


def mechanical():
    lines = {}
    for ln in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
        m = re.match(r'^(N\d):\s*(.*)$', ln.strip())
        if m:
            lines[m.group(1)] = m.group(2)
    out = []
    for lab, ls in BLOCKS.items():
        word = []
        for l in ls:
            for part in re.split(r'(<[^>]*>)', lines[l]):
              if part.startswith('<'):
                word.append((None, re.sub(r'[\[\]]', '', part[1:-1])))
                continue
              for t in part.split():
                t = t.rstrip('?')
                v = KEY.get(t)
                word.append((t, v[0] if v else None))
        out.append((lab, [word]))
    return out


def reading():
    txt = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    rd = re.findall(r'^reading: (.*)$', txt, re.M)
    res = {}
    for lab, r in zip(BLOCKS, rd):
        r = re.sub(r'«([^»]*)»', lambda m: ' ' + re.sub(r'[\[\]]', '', m.group(1)) + ' ', r)
        r = r.replace('(?)', '')
        n = iter(HOLE_SIGNS[lab])
        r = re.sub(r'\[\.\.\.(?: \d+)?\]|\[29\]', lambda m: '#' * next(n), r)
        res[lab] = r
    return res

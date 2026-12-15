"""Adapter for docs/_replay.py: the key of p. 83 applied to transcription.txt, against reading.txt, page by page.

The decode rule is decode.py's: transcription.txt writes each grid sign as its value in the key of p. 83 (plain or
dotted letter of a cell), a ligature in [ ] as its value (ae = ä, oe = ö, ue = ü, und, sch ...), {?} as a sign not
read (an open code here), '=' as the scribe's hyphen (joined) and '|' as a line break. Each sign is a unit named by
its grid shape (decode.py's GRID and LIG). Clear script in ( ) is kept as unit None to anchor the alignment; the Sun
sign in (☉)ne is the clear syllable "Son" of the reading's "Sonne", numerals and the other planet and element signs
have no letters. A page with several passages (p43a, p43b ...) is one run; reading.txt gives the cipher between
‹ › and the clear words around it abridged, so only the ‹ › text is compared. In reading.txt [C] marks the next word
as doubtful and [Sand-] / [Schwefel] are glosses (not emendations); {?} is an unread sign. The cipher marks word
division, so words are counted over cipher words.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from decode import GRID, LIG, LIG_TEXT  # noqa: E402
sys.path.pop(0)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'p. 83 of the manuscript (decode.py GRID, LIG)', 'transcription': 'transcription.txt',
           'reading': 'reading.txt'}
CLEAR = {'☉': 'son'}


def _passages():
    cur, out = None, []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        m = re.match(r'^p(\d+)[a-z]?\b', line)
        if m:
            cur = 'p' + m.group(1)
            if not out or out[-1][0] != cur:
                out.append((cur, ''))
            out[-1] = (cur, out[-1][1] + ' |')     # a new passage on the same page starts a new word
            continue
        out[-1] = (cur, out[-1][1] + ' ' + line)
    return out


def _word(w):
    units, i = [], 0
    while i < len(w):
        ch = w[i]
        if ch == '(':
            j = w.index(')', i); c = w[i + 1:j]
            units.append((None, CLEAR.get(c, c))); i = j + 1
        elif ch == '[':
            j = w.index(']', i); lig = w[i + 1:j]
            units.append((LIG[lig], LIG_TEXT.get(lig, lig))); i = j + 1
        elif ch == '{':
            j = w.index('}', i)
            units.append(('?', None)); i = j + 1
        elif ch in GRID:
            units.append((GRID[ch], ch)); i += 1
        else:
            i += 1
    return units


def mechanical():
    out = []
    for label, text in _passages():
        text = re.sub(r'=\s*\|\s*', '', text).replace('=', '').replace('|', ' ')
        out.append((label, [u for u in (_word(w) for w in text.split()) if u]))
    return out


def reading():
    pages, cur = {}, None
    for line in open(os.path.join(HERE, SOURCES['reading']), encoding='utf8'):
        line = line.rstrip('\r\n')
        if line.startswith('#'):
            continue
        m = re.match(r'^p\. (\d+)\b(.*)$', line)
        if m:
            cur = 'p' + m.group(1); pages[cur] = m.group(2); continue
        if cur:
            pages[cur] += '\n' + line
    out = {}
    for label, text in pages.items():
        s = ' '.join(re.findall(r'‹([^›]*)›', text, re.S))
        s = s.replace('[C]', ' ').replace('[Sand-]', '').replace('[Schwefel]', '').replace('{?}', '#')
        out[label] = s
    return out

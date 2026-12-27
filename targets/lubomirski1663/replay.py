"""Adapter for docs/_replay.py: key/key.tsv applied to transcription/R7519.txt, against reading/reading_lines.txt.
One number is one unit. The cipher has no word division; the lines of each cipher passage are joined, and words are
counted over the reading. Clear letters inside a passage ({..}) are kept as clear text (unit None) to anchor the
alignment and are not counted. The group lost in a hole ([hole]) has no value. 78 and 79 are word signs (Krol,
Krolowa, any case): the case ending the sentence needs is declared as polyphony of those two signs."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key/key.tsv', 'transcription': 'transcription/R7519.txt', 'reading': 'reading/reading_lines.txt'}


def _key():
    return {l.split('\t')[0]: l.split('\t')[1] for l in list(open(os.path.join(HERE, 'key', 'key.tsv'), encoding='utf8'))[1:]}


def _lines():
    out = []
    for l in open(os.path.join(HERE, 'transcription', 'R7519.txt'), encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        lab, groups, _ = l.rstrip('\n').split('|'); out.append((lab, groups))
    return out


def mechanical():
    k = _key(); lines = _lines(); labs = [a for a, _ in lines]; out = []
    for l in open(os.path.join(HERE, 'reading', 'reading_lines.txt'), encoding='utf8'):
        if l.startswith('#') or ':' not in l: continue
        span = l.split(':', 1)[0].strip(); a, b = span.split('-')
        units = []
        for lab, groups in lines[labs.index(a):labs.index(b) + 1]:
            for t in re.findall(r'\{[^}]*\}|\[hole\]|\S+', groups):
                if t.startswith('{'): units.append((None, t[1:-1]))
                elif t == '[hole]': units.append((t, None))
                else: units.append((t, k.get(t)))
        out.append((span, [units]))
    return out


def reading():
    out = {}
    for l in open(os.path.join(HERE, 'reading', 'reading_lines.txt'), encoding='utf8'):
        if l.startswith('#') or ':' not in l: continue
        lab, txt = l.split(':', 1); out[lab.strip()] = txt.replace('{', '').replace('}', '')
    return out
